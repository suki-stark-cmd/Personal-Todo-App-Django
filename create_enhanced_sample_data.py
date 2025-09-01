#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

from tasks.models import Category, Todo
from django.utils import timezone
from datetime import timedelta

def create_sample_categories():
    """Create sample categories for the todo application"""
    
    categories_data = [
        {
            'name': 'Work',
            'icon': '💼',
            'color': '#3b82f6'
        },
        {
            'name': 'Personal',
            'icon': '🏠',
            'color': '#10b981'
        },
        {
            'name': 'Shopping',
            'icon': '🛒',
            'color': '#f59e0b'
        },
        {
            'name': 'Health & Fitness',
            'icon': '🏃',
            'color': '#ef4444'
        },
        {
            'name': 'Learning',
            'icon': '📚',
            'color': '#8b5cf6'
        },
        {
            'name': 'Finance',
            'icon': '💰',
            'color': '#06b6d4'
        },
        {
            'name': 'Hobbies',
            'icon': '🎨',
            'color': '#84cc16'
        },
        {
            'name': 'Travel',
            'icon': '✈️',
            'color': '#f97316'
        }
    ]
    
    print("Creating sample categories...")
    
    for category_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=category_data['name'],
            defaults={
                'icon': category_data['icon'],
                'color': category_data['color']
            }
        )
        
        if created:
            print(f"✅ Created category: {category.icon} {category.name}")
        else:
            print(f"⚠️  Category already exists: {category.icon} {category.name}")

def create_enhanced_sample_todos():
    """Create sample todos with enhanced features"""
    
    # Get categories
    work_category = Category.objects.filter(name='Work').first()
    personal_category = Category.objects.filter(name='Personal').first()
    shopping_category = Category.objects.filter(name='Shopping').first()
    health_category = Category.objects.filter(name='Health & Fitness').first()
    learning_category = Category.objects.filter(name='Learning').first()
    
    todos_data = [
        {
            'title': 'Complete Project Proposal',
            'description': 'Finalize the Q1 project proposal and send to stakeholders for review',
            'category': work_category,
            'priority': 'high',
            'due_date': timezone.now() + timedelta(days=2),
            'is_recurring': False
        },
        {
            'title': 'Team Meeting Preparation',
            'description': 'Prepare agenda and materials for the weekly team meeting',
            'category': work_category,
            'priority': 'medium',
            'due_date': timezone.now() + timedelta(days=1),
            'is_recurring': True,
            'recurrence_type': 'weekly'
        },
        {
            'title': 'Drink Water',
            'description': 'Stay hydrated throughout the day - aim for 8 glasses',
            'category': health_category,
            'priority': 'medium',
            'is_recurring': True,
            'recurrence_type': 'daily'
        },
        {
            'title': 'Weekly Grocery Shopping',
            'description': 'Buy groceries for the week including fresh vegetables and fruits',
            'category': shopping_category,
            'priority': 'medium',
            'due_date': timezone.now() + timedelta(days=3),
            'is_recurring': True,
            'recurrence_type': 'weekly'
        },
        {
            'title': 'Learn Django Advanced Features',
            'description': 'Study Django REST Framework and implement API endpoints',
            'category': learning_category,
            'priority': 'high',
            'due_date': timezone.now() + timedelta(weeks=2)
        },
        {
            'title': 'Plan Weekend Trip',
            'description': 'Research and plan activities for the upcoming weekend getaway',
            'category': personal_category,
            'priority': 'low',
            'due_date': timezone.now() + timedelta(days=5)
        },
        {
            'title': 'Exercise Routine',
            'description': '30 minutes of cardio and strength training',
            'category': health_category,
            'priority': 'medium',
            'is_recurring': True,
            'recurrence_type': 'daily'
        }
    ]
    
    print("\nCreating enhanced sample todos...")
    
    for todo_data in todos_data:
        todo, created = Todo.objects.get_or_create(
            title=todo_data['title'],
            defaults=todo_data
        )
        
        if created:
            print(f"✅ Created todo: {todo.title}")
            
            # Create some subtasks for complex todos
            if todo.title == 'Complete Project Proposal':
                subtasks = [
                    'Research market trends and competitor analysis',
                    'Draft project timeline and milestones',
                    'Calculate budget and resource requirements',
                    'Review and proofread the final document'
                ]
                
                for i, subtask_title in enumerate(subtasks):
                    subtask = Todo.objects.create(
                        title=subtask_title,
                        parent_todo=todo,
                        category=work_category,
                        priority='medium'
                    )
                    print(f"   ➕ Added subtask: {subtask.title}")
                    
                    # Mark some subtasks as completed
                    if i < 2:
                        subtask.is_complete = True
                        subtask.completed_at = timezone.now() - timedelta(hours=i+1)
                        subtask.save()
                        print(f"   ✅ Marked subtask as completed: {subtask.title}")
            
            elif todo.title == 'Learn Django Advanced Features':
                subtasks = [
                    'Set up Django REST Framework',
                    'Create API serializers',
                    'Implement viewsets and routers',
                    'Add authentication and permissions',
                    'Write API documentation'
                ]
                
                for subtask_title in subtasks:
                    subtask = Todo.objects.create(
                        title=subtask_title,
                        parent_todo=todo,
                        category=learning_category,
                        priority='medium'
                    )
                    print(f"   ➕ Added subtask: {subtask.title}")
        else:
            print(f"⚠️  Todo already exists: {todo.title}")

if __name__ == '__main__':
    create_sample_categories()
    create_enhanced_sample_todos()
    print("\n🎉 Sample data created successfully!")
    print("\nYou can now:")
    print("1. Run the development server: python manage.py runserver")
    print("2. Visit http://127.0.0.1:8000 to see your enhanced todo list")
    print("3. Try the new features: categories, subtasks, recurring tasks, and Pomodoro timer!")
