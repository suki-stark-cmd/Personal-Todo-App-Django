# Django Todo List Application

A comprehensive, feature-rich Django todo list application with modern UI/UX, personal productivity features, and complete CRUD functionality.

## ✨ Features

### Core Functionality
- ✅ **Add, Edit, Delete Todos** - Full CRUD operations
- ✅ **Mark Complete/Incomplete** - Toggle completion status
- ✅ **Priority Levels** - High, Medium, Low priority with visual indicators
- ✅ **Due Dates** - Set deadlines with overdue detection
- ✅ **Rich Descriptions** - Add detailed descriptions to todos

### Enhanced Productivity Features
- 🏷️ **Categories & Tags** - Organize tasks with color-coded categories
- 🔄 **Recurring Tasks** - Daily, weekly, monthly recurring options
- 📝 **Subtasks & Checklists** - Break large tasks into smaller steps
- 🍅 **Pomodoro Timer** - Built-in timer for focused work sessions
- 📊 **Progress Tracking** - Visual progress bars and completion statistics
- 📋 **Task Details** - Comprehensive task detail pages with history

### Advanced Features
- 📊 **Dashboard Analytics** - Visual statistics and progress tracking
- 🎯 **Smart Filtering** - Filter by status, category, and search
- ⏰ **Time Tracking** - Creation and update timestamps
- 🚨 **Overdue Detection** - Automatic detection and highlighting
- 📱 **Responsive Design** - Works perfectly on all devices
- 💫 **Modern UI** - Beautiful gradients, animations, and icons

### Admin Features
- 🔧 **Enhanced Admin Panel** - Rich admin interface with filtering and search
- 📈 **Bulk Operations** - Manage multiple todos at once
- 🔍 **Advanced Search** - Search by title and description

## Project Structure

```
todolist/
├── manage.py              # Django management script
├── db.sqlite3            # SQLite database
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
├── LEARN_DJANGO_TODO.txt # Learning guide
├── todolist/             # Main project directory
│   ├── settings.py       # Project settings
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
└── tasks/                # Todo app directory
    ├── models.py        # Todo model with advanced fields
    ├── views.py         # Enhanced view functions
    ├── urls.py          # App URL patterns
    ├── admin.py         # Enhanced admin configuration
    ├── templates/       # HTML templates with modern design
    │   └── tasks/
    │       ├── todo_list.html    # Dashboard with analytics
    │       ├── add_todo.html     # Enhanced add form
    │       └── edit_todo.html    # Edit form with full features
    └── static/          # CSS and static files
        └── tasks/css/
            └── style.css # Modern styling with animations
```

## Model Schema

The Todo model includes the following fields:

```python
class Todo(models.Model):
    title = models.CharField(max_length=200)           # Todo title
    description = models.TextField(blank=True)         # Optional description
    completed = models.BooleanField(default=False)     # Completion status
    created_at = models.DateTimeField(auto_now_add=True) # Creation timestamp
    updated_at = models.DateTimeField(auto_now=True)   # Last update timestamp
    due_date = models.DateTimeField(blank=True)        # Optional due date
    priority = models.CharField(                       # Priority level
        choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')]
    )
```

## Installation and Setup

1. **Clone or download this project**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser and visit:**
   - Main app: http://127.0.0.1:8000/
   - Admin interface: http://127.0.0.1:8000/admin/

## How to Use

### Dashboard Overview
- **Statistics Cards**: View total, pending, completed, and overdue todos at a glance
- **Progress Bar**: Visual representation of completion percentage
- **Filter Tabs**: Quick filtering by status (All, Pending, Completed, Overdue)

### Managing Todos
1. **Adding Todos**:
   - Click "Add New Todo" button
   - Fill in title (required), description (optional)
   - Set priority level (Low, Medium, High)
   - Set due date and time (optional)
   - Click "Create Todo"

2. **Editing Todos**:
   - Click the edit (pencil) icon on any todo
   - Modify any field including priority and due date
   - View creation and update timestamps
   - Toggle completion status directly from edit page

3. **Quick Actions**:
   - **Complete/Undo**: Click the checkmark/undo button
   - **Delete**: Click the trash icon (with confirmation)
   - **Edit**: Click the pencil icon

### Visual Indicators
- **Priority Badges**: Color-coded priority levels (🔴 High, 🟡 Medium, 🟢 Low)
- **Due Date Warnings**: Overdue items highlighted in red
- **Completion Status**: Completed items have green background and strikethrough
- **Time Until Due**: Dynamic countdown for upcoming deadlines

### Admin Interface
- Access at `/admin/` with superuser credentials
- Enhanced interface with:
  - List filtering by completion, priority, and dates
  - Search functionality across titles and descriptions
  - Bulk operations for multiple todos
  - Organized fieldsets for easy data entry

## Learning Objectives

This project demonstrates:

1. **Django Project Structure**: Understanding how Django organizes code
2. **Models**: Defining data structures with Django ORM
3. **Views**: Creating function-based views for CRUD operations
4. **Templates**: Building HTML templates with Django template language
5. **URLs**: Setting up URL routing and patterns
6. **Static Files**: Serving CSS and other static content
7. **Forms**: Handling user input and form submission
8. **Admin Interface**: Using Django's built-in admin panel

## Key Django Concepts Covered

- **MTV Pattern**: Model-Template-View architecture
- **ORM**: Object-Relational Mapping for database operations
- **Template Inheritance**: Reusable template components
- **URL Routing**: Mapping URLs to view functions
- **Static Files**: CSS, JavaScript, and image handling
- **CSRF Protection**: Security features built into Django
- **Database Migrations**: Managing database schema changes

## Next Steps for Learning

1. **User Authentication**: Add user registration and login
2. **Categories**: Organize todos into categories
3. **Due Dates**: Add deadline functionality
4. **Search**: Implement todo search functionality
5. **API**: Create a REST API using Django REST Framework
6. **Testing**: Write unit tests for your application
7. **Deployment**: Deploy to platforms like Heroku or PythonAnywhere

## Technologies Used

- **Backend**: Django 4.2.23, Python 3.9
- **Database**: SQLite (included with Django)
- **Frontend**: HTML5, CSS3 (no JavaScript frameworks)
- **Styling**: Custom CSS with responsive design

## File Explanations

### Backend Files
- `models.py`: Defines the Todo model with title and completed fields
- `views.py`: Contains all view functions for CRUD operations
- `urls.py`: Maps URLs to view functions
- `admin.py`: Registers models with Django admin
- `settings.py`: Project configuration and installed apps

### Frontend Files
- `todo_list.html`: Main page displaying all todos
- `add_todo.html`: Form page for adding new todos
- `style.css`: All styling for the application

## Common Django Commands

```bash
# Start development server
python manage.py runserver

# Create migrations after model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser

# Open Django shell for testing
python manage.py shell
```

## Troubleshooting

**Server won't start?**
- Make sure you're in the project directory
- Check that Django is installed: `pip list | findstr Django`
- Ensure migrations are applied: `python manage.py migrate`

**CSS not loading?**
- Run `python manage.py collectstatic` (for production)
- Check that `DEBUG = True` in settings.py (for development)

**Database errors?**
- Delete `db.sqlite3` and run `python manage.py migrate` again
- This will create a fresh database

## Contributing

This is a learning project! Feel free to:
- Add new features
- Improve the styling
- Fix bugs
- Add documentation

Remember to test your changes before committing!

---

Happy coding! 🚀
