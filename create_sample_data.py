#!/usr/bin/env python
import os
import sys
import django
from datetime import datetime, timedelta

# Setup Django environment
sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

from tasks.models import Todo
from django.utils import timezone

def create_sample_data():
    """Create some sample todos to showcase the beautiful UI"""
    
    # Clear existing todos first
    Todo.objects.all().delete()
    
    now = timezone.now()
    
    sample_todos = [
        {
            'title': '🎯 Complete Django Todo Project',
            'description': 'Finish building the complete Django todo list application with modern UI, time tracking, and all CRUD operations.',
            'priority': 'high',
            'due_date': now + timedelta(days=1),
            'completed': False
        },
        {
            'title': '📚 Study Django Documentation',
            'description': 'Read through Django official documentation to understand advanced concepts like middleware, signals, and custom template tags.',
            'priority': 'medium',
            'due_date': now + timedelta(days=3),
            'completed': False
        },
        {
            'title': '💻 Set up Development Environment',
            'description': 'Install Python, Django, and set up virtual environment for web development projects.',
            'priority': 'high',
            'due_date': now - timedelta(hours=2),  # Overdue
            'completed': True
        },
        {
            'title': '🎨 Design Modern UI/UX',
            'description': 'Create a beautiful, responsive design with modern CSS, gradients, and smooth animations.',
            'priority': 'medium',
            'due_date': now + timedelta(hours=6),
            'completed': True
        },
        {
            'title': '🚀 Deploy to Production',
            'description': 'Deploy the Django application to a cloud platform like Heroku, AWS, or DigitalOcean.',
            'priority': 'low',
            'due_date': now + timedelta(days=7),
            'completed': False
        },
        {
            'title': '📝 Write Unit Tests',
            'description': 'Write comprehensive unit tests for all models, views, and forms to ensure code quality.',
            'priority': 'medium',
            'due_date': now + timedelta(days=2),
            'completed': False
        },
        {
            'title': '🔒 Add User Authentication',
            'description': 'Implement user registration, login, logout functionality so multiple users can have their own todos.',
            'priority': 'high',
            'due_date': now + timedelta(days=5),
            'completed': False
        },
        {
            'title': '📱 Make it Mobile Responsive',
            'description': 'Ensure the application works perfectly on mobile devices with touch-friendly interface.',
            'priority': 'low',
            'due_date': now + timedelta(hours=12),
            'completed': True
        },
        {
            'title': '⚡ Optimize Performance',
            'description': 'Add database indexing, query optimization, and caching to improve application performance.',
            'priority': 'low',
            'due_date': now + timedelta(days=10),
            'completed': False
        },
        {
            'title': '📊 Add Analytics Dashboard',
            'description': 'Create a dashboard with charts and graphs showing todo completion rates and productivity metrics.',
            'priority': 'medium',
            'due_date': now - timedelta(days=1),  # Overdue
            'completed': False
        }
    ]
    
    for todo_data in sample_todos:
        Todo.objects.create(**todo_data)
    
    print(f"✅ Created {len(sample_todos)} sample todos!")
    print("🎉 Your Django Todo List is now populated with sample data!")
    print("🌐 Visit http://127.0.0.1:8000/ to see the beautiful UI in action!")

if __name__ == '__main__':
    create_sample_data()
