# Event Registration System

A Django-based backend project for managing events and user registrations, developed as part of the CodeAlpha internship.

## Features

- Django-powered backend.
- Database-backed event management.
- Create and manage events through Django Admin.
- Retrieve a list of available events.
- Event detail API endpoint.
- Database models for events and user registrations.
- Registration model linked to users and events.
- Duplicate registration prevention.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/sukhpreetsingh04/codealpha-event-registration-system.git
cd codealpha-event-registration-system
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Apply database migrations**

```bash
python manage.py migrate
```

**6. Run the development server**

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/` | API status |
| GET | `/api/events/` | Retrieve all events |
| GET | `/api/events/<id>/` | Event details |

## Admin Panel

Visit `http://127.0.0.1:8000/admin/` to manage events and registrations.

## Future Improvements

- User authentication and authorization.
- Event registration API.
- View and cancel user registrations.
- Event capacity validation.
- Registration management and error handling.
