# Online Recipe Platform

## Overview
A full-featured web application for discovering, sharing, and managing cooking recipes. Built with Django, Bootstrap 5, SQLite3, and vanilla JavaScript.

## Technology Stack
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend**: Python 3.11, Django 5.2
- **Database**: SQLite3
- **Image Handling**: Pillow

## Project Structure
```
recipe_platform/          # Django project settings
  - settings.py           # Configuration
  - urls.py              # Main URL routing
  - wsgi.py              # WSGI entry point

recipes/                  # Main app
  - models.py            # Category, Recipe, Review models
  - views.py             # All view functions
  - forms.py             # User registration, recipe, review forms
  - urls.py              # App URL patterns
  - admin.py             # Admin panel configuration
  - templates/           # HTML templates
    - base.html          # Base layout with Bootstrap
    - recipes/           # Recipe-related templates
    - registration/      # Auth templates

static/                  # Static files (CSS, JS, images)
media/                   # Uploaded recipe images
```

## Key Features
1. **User Authentication**: Register, login, logout with encrypted passwords
2. **Recipe Management**: Add, edit, delete, view recipes with images
3. **Categories**: Cuisine types, meal types, dietary preferences
4. **Search & Filter**: By name, ingredients, cuisine, difficulty, cooking time
5. **Rating & Reviews**: 5-star rating system with comments
6. **Admin Panel**: Full CRUD for all models at /admin/

## Running the Application
```bash
python manage.py runserver 0.0.0.0:5000
```

## Demo Account
- Username: `demo`
- Password: `demo1234`

## Admin Access
Create superuser: `python manage.py createsuperuser`

## Database
SQLite3 database at `db.sqlite3`. Migrations in `recipes/migrations/`.

## Sample Data
Run `python manage.py setup_sample_data` to populate categories and sample recipes.
