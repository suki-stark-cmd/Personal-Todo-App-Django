from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import Todo, Category, PomodoroSession
from django.db.models import Q, Count, Avg
from django.contrib import messages
from datetime import datetime
import json

# Create your views here.

def todo_list(request):
    filter_type = request.GET.get('filter', 'all')
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    todos = Todo.objects.filter(parent_todo__isnull=True)  # Only show parent tasks
    
    if search_query:
        todos = todos.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    if category_filter:
        todos = todos.filter(category_id=category_filter)
    
    if filter_type == 'active':
        todos = todos.filter(completed=False)
    elif filter_type == 'completed':
        todos = todos.filter(completed=True)
    elif filter_type == 'overdue':
        todos = todos.filter(due_date__lt=timezone.now(), completed=False)
    elif filter_type == 'high':
        todos = todos.filter(priority='high')
    
    todos = todos.order_by('-created_at')
    
    # Calculate statistics
    total_todos = Todo.objects.filter(parent_todo__isnull=True).count()
    completed_todos = Todo.objects.filter(parent_todo__isnull=True, completed=True).count()
    pending_todos = total_todos - completed_todos
    overdue_todos = Todo.objects.filter(
        parent_todo__isnull=True,
        due_date__lt=timezone.now(), 
        completed=False
    ).count()
    
    # Get categories for filter dropdown
    categories = Category.objects.all().order_by('name')
    
    # Calculate completion percentage
    completion_percentage = (completed_todos / total_todos * 100) if total_todos > 0 else 0
    
    context = {
        'todos': todos,
        'filter_type': filter_type,
        'search_query': search_query,
        'category_filter': category_filter,
        'categories': categories,
        'completed_count': completed_todos,
        'pending_count': pending_todos,
        'overdue_count': overdue_todos,
        'total_count': total_todos,
        'stats': {
            'total': total_todos,
            'completed': completed_todos,
            'pending': pending_todos,
            'overdue': overdue_todos,
            'completion_percentage': round(completion_percentage, 1)
        }
    }
    
    return render(request, 'tasks/modern_todo_list.html', context)

def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'medium')
        due_date_str = request.POST.get('due_date')
        category_id = request.POST.get('category')
        is_recurring = request.POST.get('is_recurring') == 'on'
        recurrence_type = request.POST.get('recurrence_type', 'daily')
        parent_todo_id = request.POST.get('parent_todo')
        
        if title:
            due_date = None
            if due_date_str:
                try:
                    due_date = datetime.strptime(due_date_str, '%Y-%m-%dT%H:%M')
                    due_date = timezone.make_aware(due_date)
                except ValueError:
                    messages.error(request, 'Invalid date format')
                    context = {
                        'categories': Category.objects.all().order_by('name'),
                        'recurrence_choices': Todo.RECURRENCE_CHOICES,
                        'now': timezone.now()
                    }
                    return render(request, 'tasks/modern_add_todo.html', context)
            
            todo = Todo.objects.create(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date,
                category_id=category_id if category_id else None,
                is_recurring=is_recurring,
                recurrence_type=recurrence_type if is_recurring else 'daily',
                parent_todo_id=parent_todo_id if parent_todo_id else None
            )
            
            messages.success(request, f'Todo "{title}" added successfully!')
            
            # If it's a subtask, redirect to parent task detail
            if parent_todo_id:
                return redirect('todo_detail', todo_id=parent_todo_id)
            
            return redirect('todo_list')
        else:
            messages.error(request, 'Title is required')
    
    categories = Category.objects.all().order_by('name')
    parent_todo_id = request.GET.get('parent')
    parent_todo = None
    if parent_todo_id:
        parent_todo = get_object_or_404(Todo, id=parent_todo_id)
    
    context = {
        'categories': categories,
        'parent_todo': parent_todo,
        'recurrence_choices': Todo.RECURRENCE_CHOICES,
        'now': timezone.now()
    }
    return render(request, 'tasks/modern_add_todo.html', context)

def edit_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    
    if request.method == 'POST':
        todo.title = request.POST.get('title', todo.title)
        todo.description = request.POST.get('description', todo.description)
        todo.priority = request.POST.get('priority', todo.priority)
        due_date_str = request.POST.get('due_date')
        
        category_id = request.POST.get('category')
        todo.category_id = category_id if category_id else None
        
        # Handle completion status
        was_complete = todo.completed
        todo.completed = 'completed' in request.POST
        
        # Set completion time and handle recurring tasks
        if todo.completed and not was_complete:
            todo.completed_at = timezone.now()
            # If it's a recurring task, create the next occurrence
            if todo.is_recurring:
                todo.create_next_recurrence()
        elif not todo.completed and was_complete:
            todo.completed_at = None
        
        # Handle recurring settings
        todo.is_recurring = request.POST.get('is_recurring') == 'on'
        todo.recurrence_type = request.POST.get('recurrence_type', todo.recurrence_type)
        
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%dT%H:%M')
                todo.due_date = timezone.make_aware(due_date)
            except ValueError:
                messages.error(request, 'Invalid date format')
                context = {
                    'todo': todo,
                    'categories': Category.objects.all().order_by('name'),
                    'recurrence_choices': Todo.RECURRENCE_CHOICES
                }
                return render(request, 'tasks/modern_edit_todo.html', context)
        else:
            todo.due_date = None
        
        todo.save()
        messages.success(request, f'Todo "{todo.title}" updated successfully!')
        
        # If it's a subtask, redirect to parent task detail
        if todo.parent_todo:
            return redirect('todo_detail', todo_id=todo.parent_todo.id)
        
        return redirect('todo_list')
    
    categories = Category.objects.all().order_by('name')
    context = {
        'todo': todo,
        'categories': categories,
        'recurrence_choices': Todo.RECURRENCE_CHOICES
    }
    return render(request, 'tasks/modern_edit_todo.html', context)

def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    title = todo.title
    parent_todo = todo.parent_todo
    todo.delete()
    
    messages.success(request, f'Todo "{title}" deleted successfully!')
    
    # If it was a subtask, redirect to parent task detail
    if parent_todo:
        return redirect('todo_detail', todo_id=parent_todo.id)
    
    return redirect('todo_list')

def todo_detail(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    subtasks = Todo.objects.filter(parent_todo=todo).order_by('created_at')
    
    # Get Pomodoro sessions for this task
    pomodoro_sessions = PomodoroSession.objects.filter(todo=todo).order_by('-start_time')[:10]
    
    context = {
        'todo': todo,
        'subtasks': subtasks,
        'pomodoro_sessions': pomodoro_sessions,
    }
    return render(request, 'tasks/todo_detail.html', context)

def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    was_complete = todo.completed
    todo.completed = not todo.completed
    
    if todo.completed and not was_complete:
        todo.completed_at = timezone.now()
        # If it's a recurring task, create the next occurrence
        if todo.is_recurring:
            todo.create_next_recurrence()
            messages.success(request, f'Todo "{todo.title}" completed! Next occurrence created.')
        else:
            messages.success(request, f'Todo "{todo.title}" completed!')
    elif not todo.completed and was_complete:
        todo.completed_at = None
        messages.success(request, f'Todo "{todo.title}" marked as pending!')
    
    todo.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'status': 'success', 'completed': todo.completed})
    
    return redirect('todo_list')

@require_http_methods(["POST"])
def start_pomodoro(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    
    # End any active pomodoro sessions for this user
    active_sessions = PomodoroSession.objects.filter(
        todo__in=Todo.objects.all(),
        end_time__isnull=True
    )
    for session in active_sessions:
        session.end_time = timezone.now()
        session.save()
    
    # Start new pomodoro session
    session = PomodoroSession.objects.create(
        todo=todo,
        start_time=timezone.now()
    )
    
    return JsonResponse({
        'status': 'success',
        'session_id': session.id,
        'started_at': session.start_time.isoformat()
    })

@require_http_methods(["POST"])
def end_pomodoro(request, session_id):
    session = get_object_or_404(PomodoroSession, id=session_id)
    session.end_time = timezone.now()
    session.completed = True
    session.save()
    
    return JsonResponse({
        'status': 'success',
        'duration': session.actual_duration,
        'ended_at': session.end_time.isoformat()
    })

def category_list(request):
    categories = Category.objects.annotate(
        todo_count=Count('todo')
    ).order_by('name')
    
    context = {'categories': categories}
    return render(request, 'tasks/category_list.html', context)

def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        color = request.POST.get('color', '#3b82f6')
        icon = request.POST.get('icon', '📋')
        
        if name:
            Category.objects.create(
                name=name,
                color=color,
                icon=icon
            )
            messages.success(request, f'Category "{name}" added successfully!')
            return redirect('category_list')
        else:
            messages.error(request, 'Category name is required')
    
    return render(request, 'tasks/add_category.html')