# Event Registration System

A Django-based backend application for managing events and user registrations, developed as part of the CodeAlpha internship.

## Features

- Django-powered backend.
- Database-backed event management.
- Create and manage events through Django Admin.
- Retrieve all available events.
- Retrieve individual event details.
- Database models for events and user registrations.
- User-event relationships through foreign keys.
- Duplicate registration prevention.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Development Environment

Developed and tested using:

- **OS:** Windows with WSL2
- **Environment:** Ubuntu on WSL
- **Terminal:** Linux Bash
- **Editor:** Visual Studio Code

All development, coding, dependency management, and project execution are performed within the WSL environment.

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/sukhpreetsingh04/codealpha-event-registration-system.git
cd codealpha-event-registration-system
```

**2. Create a virtual environment**

```bash
python3 -m venv venv
```

**3. Activate the environment**

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Apply database migrations**

```bash
python manage.py migrate
```

**6. Start the development server**

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/` | Check API status |
| GET | `/api/events/` | Retrieve all events |
| GET | `/api/events/<id>/` | Retrieve event details |

## Admin Panel

Access Django Admin at:

`http://127.0.0.1:8000/admin/`

Use the admin panel to manage events and registrations.

## Planned Improvements

- User authentication and authorization.
- Event registration API.
- View and cancel user registrations.
- Event capacity validation.
- Registration validation and error handling.