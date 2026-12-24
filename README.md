# Event Registration System

A backend project built using **Python and Django** as part of the CodeAlpha Backend Development Internship.

The project focuses on building an event management system where events can be created, stored, retrieved, and eventually connected with user registrations.

## Tech Stack

- **Language:** Python
- **Backend Framework:** Django
- **API:** Django HTTP and JSON responses
- **Database:** SQLite
- **Additional Packages:** Django REST Framework, python-dotenv

## Current Implementation

### 1. Project Setup
- Configured a Django project with a dedicated `events` application.
- Separated project-level URL configuration from application-level routing.
- Configured environment variables for managing the Django secret key.

### 2. Event Management
- Created an `Event` model with title, description, date, venue, and capacity fields.
- Implemented an API endpoint to retrieve all available events.
- Implemented an event-detail endpoint to retrieve and return individual event details using the event ID.

### 3. User Registrations
- Created a `Registration` model connecting users with events.
- Used Django's configured user model through a foreign-key relationship.
- Added automatic registration timestamps.
- Enforced a unique constraint to prevent the same user from registering for the same event more than once.

### 4. Django Admin
- Registered the `Event` and `Registration` models with Django Admin.
- Enabled database record management through the administrative interface.

### 5. Database
- Configured SQLite as the development database.
- Created Django migrations for managing database schema changes.
- Used Django ORM for database operations.

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the application welcome message. |
| GET | `/api/` | Returns API status information. |
| GET | `/api/events/` | Retrieves the list of events. |
| GET | `/api/events/<event_id>/` | Retrieves details of a specific event. |

## Project Structure

```text
codealpha-event-registration-system/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── events/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .env
├── .gitignore
├── manage.py
└── README.md
```

## Getting Started

### Prerequisites

- Python
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sukhpreetsingh04/codealpha-event-registration-system.git

cd codealpha-event-registration-system
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
secret_key_django=your_django_secret_key
```

Replace the placeholder with a Django secret key.

### 5. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the prompts to configure the administrator account.

### 7. Start the development server

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## Django Admin

Access the administrative interface at:

```text
http://127.0.0.1:8000/admin/
```

Log in using the superuser credentials created earlier.

## Project Status

The project is currently under development. The Django project structure, event and registration models, database configuration, basic API routing, and administrative integration are in place.