# Django PostgreSQL User Management System

A web application built with Django and PostgreSQL that provides user management functionality with different user roles (Admin, User, and Guest).

## Project Structure

The project consists of three main Django apps:
- **Admin**: Handles administrative functions and district/place management
- **User**: Manages user profiles and authentication
- **Guest**: Handles guest user registration and access

## Features

### Admin Module
- District management
- Place management
- User list viewing and management

### User Module
- User authentication
- Profile management
- Password change functionality
- Profile editing

### Guest Module
- User registration
- Login functionality
- Place-based Ajax functionality

## Technology Stack

- Python/Django 5.2.7
- PostgreSQL (using psycopg2 2.9.11)
- HTML/Templates

## Setup Instructions

1. Create and activate a virtual environment:
```bash
python -m venv MainEnv
MainEnv\Scripts\activate
```

2. Install the required dependencies:
```bash
pip install -r req.txt
```

3. Configure PostgreSQL database settings in `DPSQL/settings.py`

4. Run migrations:
```bash
python manage.py migrate
```

5. Start the development server:
```bash
python manage.py runserver
```

## Project Structure Overview

```
├── Admin/                  # Admin module
│   ├── Templates/         # Admin templates
│   └── migrations/        # Database migrations
├── User/                  # User module
│   ├── Templates/         # User templates
│   └── migrations/        # Database migrations
├── Guest/                 # Guest module
│   ├── Templates/         # Guest templates
│   └── migrations/        # Database migrations
├── DPSQL/                 # Main project settings
├── user_photos/           # User photo storage
└── manage.py             # Django management script
```

## Features by User Type

### Admin Users
- View and manage district information
- View and manage place information
- Access user list and management

### Regular Users
- View and edit profile
- Change password
- Access personalized dashboard

### Guest Users
- Register new account
- Login to the system
- View available places

## Templates

### Admin Templates
- District.html - District management interface
- Place.html - Place management interface
- UserList.html - User list view

### User Templates
- Home.html - User dashboard
- Profile.html - User profile view
- Changepassword.html - Password change interface
- Editprofile.html - Profile editing interface

### Guest Templates
- Login.html - User login interface
- User.html - User registration
- Ajaxplace.html - Dynamic place selection

## Maintenance

Keep dependencies updated using:
```bash
pip install --upgrade -r req.txt
```

## Dependencies

- Django 5.2.7
- psycopg2 2.9.11
- Other dependencies as listed in req.txt