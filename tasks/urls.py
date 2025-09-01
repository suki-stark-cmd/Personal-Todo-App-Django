from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('add/', views.add_todo, name='add_todo'),
    path('edit/<int:todo_id>/', views.edit_todo, name='edit_todo'),
    path('delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),
    path('complete/<int:todo_id>/', views.complete_todo, name='complete_todo'),
    path('detail/<int:todo_id>/', views.todo_detail, name='todo_detail'),
    
    # Pomodoro timer URLs
    path('pomodoro/start/<int:todo_id>/', views.start_pomodoro, name='start_pomodoro'),
    path('pomodoro/end/<int:session_id>/', views.end_pomodoro, name='end_pomodoro'),
    
    # Category management URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.add_category, name='add_category'),
]
