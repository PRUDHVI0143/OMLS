# Online Course Management System (OCMS)

A scalable, production-ready backend for managing online courses built with Django REST Framework.

## Features
- **Custom User Model**: Role-based access control (Student, Instructor, Admin).
- **Course Management**: Categories, Courses, Modules, and Lectures.
- **Enrollment System**: Track student progress per lecture.
- **Review System**: Student ratings and feedback.
- **Admin Dashboard**: Analytics and top-performing courses.
- **JWT Authentication**: Secure stateless authentication with SimpleJWT.
- **Redis Caching**: Optimized performance for public listings and stats.
- **PostgreSQL**: Robust relational database structure.

## Tech Stack
- Django 6.0+
- Django REST Framework
- PostgreSQL
- Redis
- SimpleJWT (Auth)
- Vanilla HTML/CSS/JS (Frontend)

## Setup Instructions

### 1. Prerequisites
- Python 3.14+
- PostgreSQL
- Redis Server

### 2. Database Setup
Create a PostgreSQL database named `ocms_db`:
```sql
CREATE DATABASE ocms_db;
```

### 3. Installation
```bash
# Clone the repository
cd OLMS

# Install dependencies
pip install django djangorestframework djangorestframework-simplejwt django-redis psycopg2-binary django-filter django-cors-headers
```

### 4. Configuration
Update `ocms/settings.py` with your database credentials if different from:
- USER: `postgres`
- PASSWORD: `password`

Ensure Redis is running on `localhost:6379`.

### 5. Run Migrations
```bash
python manage.py makemigrations accounts courses enrollments reviews dashboard
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Run Server
```bash
python manage.py runserver
```

## API Endpoints
- `/api/auth/register/` - POST
- `/api/auth/login/` - POST
- `/api/courses/` - GET (Cached)
- `/api/enroll/` - POST
- `/api/admin/analytics/` - GET (Admin Only, Cached)

## Frontend
Open `frontend/login.html` in your browser to start. Ensure the backend is running on `http://localhost:8000`.
