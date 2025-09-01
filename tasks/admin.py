from django.contrib import admin
from .models import Todo, Category, PomodoroSession

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'color', 'icon', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'completed', 'priority', 'is_recurring', 'due_date', 'created_at']
    list_filter = ['completed', 'priority', 'category', 'is_recurring', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['completed', 'priority']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'category')
        }),
        ('Task Details', {
            'fields': ('priority', 'due_date', 'completed', 'completed_at')
        }),
        ('Recurring Settings', {
            'fields': ('is_recurring', 'recurrence_type'),
            'classes': ('collapse',),
        }),
        ('Subtasks', {
            'fields': ('parent_todo',),
            'classes': ('collapse',),
        }),
    )

@admin.register(PomodoroSession)
class PomodoroSessionAdmin(admin.ModelAdmin):
    list_display = ['todo', 'start_time', 'end_time', 'duration_minutes', 'completed']
    list_filter = ['completed', 'start_time']
    search_fields = ['todo__title']
    ordering = ['-start_time']
    date_hierarchy = 'start_time'
