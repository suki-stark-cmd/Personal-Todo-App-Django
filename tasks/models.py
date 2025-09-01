from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=7, default='#667eea')  # Hex color
    icon = models.CharField(max_length=20, default='📝')  # Emoji icon
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
    
    def __str__(self):
        return f"{self.icon} {self.name}"

class Todo(models.Model):
    RECURRENCE_CHOICES = [
        ('none', 'No Repeat'),
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateTimeField(blank=True, null=True)
    priority = models.CharField(
        max_length=10,
        choices=[
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ],
        default='medium'
    )
    
    # New enhanced features
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    is_recurring = models.BooleanField(default=False)
    recurrence_type = models.CharField(max_length=20, choices=RECURRENCE_CHOICES, default='none')
    parent_todo = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='subtasks')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    
    @property
    def is_overdue(self):
        if self.due_date and not self.completed:
            return timezone.now() > self.due_date
        return False
    
    @property
    def subtasks_completed(self):
        """Return the number of completed subtasks"""
        return self.subtasks.filter(completed=True).count()
    
    @property 
    def completion_percentage(self):
        """Calculate completion percentage based on subtasks"""
        total_subtasks = self.subtasks.count()
        if total_subtasks == 0:
            return 100 if self.completed else 0
        
        completed_subtasks = self.subtasks_completed
        return (completed_subtasks / total_subtasks) * 100
    
    @property
    def time_until_due(self):
        if self.due_date and not self.completed:
            delta = self.due_date - timezone.now()
            if delta.total_seconds() > 0:
                if delta.days > 0:
                    return f"{delta.days} days"
                elif delta.seconds > 3600:
                    hours = delta.seconds // 3600
                    return f"{hours} hours"
                else:
                    minutes = delta.seconds // 60
                    return f"{minutes} minutes"
        return None
    
    @property
    def completion_percentage(self):
        """Calculate completion percentage for todos with subtasks"""
        if not self.subtasks.exists():
            return 100 if self.completed else 0
        
        total_subtasks = self.subtasks.count()
        completed_subtasks = self.subtasks.filter(completed=True).count()
        return int((completed_subtasks / total_subtasks) * 100) if total_subtasks > 0 else 0
    
    def create_next_recurrence(self):
        """Create the next occurrence of a recurring task"""
        if not self.is_recurring or self.recurrence_type == 'none':
            return None
            
        next_due_date = None
        if self.due_date:
            if self.recurrence_type == 'daily':
                next_due_date = self.due_date + timezone.timedelta(days=1)
            elif self.recurrence_type == 'weekly':
                next_due_date = self.due_date + timezone.timedelta(weeks=1)
            elif self.recurrence_type == 'monthly':
                # Approximate monthly recurrence
                next_due_date = self.due_date + timezone.timedelta(days=30)
        
        # Create new todo for next occurrence
        next_todo = Todo.objects.create(
            title=self.title,
            description=self.description,
            priority=self.priority,
            due_date=next_due_date,
            category=self.category,
            is_recurring=True,
            recurrence_type=self.recurrence_type
        )
        return next_todo

class PomodoroSession(models.Model):
    todo = models.ForeignKey(Todo, on_delete=models.CASCADE, related_name='pomodoro_sessions')
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    duration_minutes = models.IntegerField(default=25)  # Standard Pomodoro is 25 minutes
    completed = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-start_time']
    
    def __str__(self):
        return f"Pomodoro for {self.todo.title} - {self.start_time.strftime('%H:%M')}"
    
    @property
    def actual_duration(self):
        if self.end_time:
            delta = self.end_time - self.start_time
            return int(delta.total_seconds() / 60)  # Return minutes
        return 0