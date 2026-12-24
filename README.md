# Event Registration System

A backend project built using **Python and Django** as part of the CodeAlpha Backend Development Internship.

The project provides an API for managing events and user registrations, including event discovery, registration, viewing personal registrations, and cancelling registrations.

## Tech Stack

- **Language:** Python
- **Backend Framework:** Django
- **API:** Django REST Framework and Django HTTP responses
- **Database:** SQLite
- **Authentication:** Token-based authentication using Django REST Framework
- **Additional Packages:** `djangorestframework`, `python-dotenv`

## Implementation

### 1. Project Setup
- Configured a Django project with a dedicated `events` application.
- Separated project-level URL configuration from application-level routing.
- Configured environment variables for managing the Django secret key.

### 2. Event Management
- Created an `Event` model with title, description, date, venue, and capacity fields.
- Implemented an API endpoint to retrieve the list of events.
- Implemented an event-detail endpoint to retrieve individual event information using its ID.
- Integrated event management with Django Admin.

### 3. User Authentication
- Implemented user registration using Django's built-in User model.
- Integrated token-based authentication using Django REST Framework.
- Implemented a login endpoint that returns an authentication token.
- Protected registration-related endpoints using token authentication and authenticated-user permissions.

### 4. Event Registrations
- Created a `Registration` model connecting users with events.
- Added automatic registration timestamps.
- Enforced a unique constraint to prevent duplicate registrations by the same user for the same event.
- Implemented event registration with event capacity validation.
- Implemented an endpoint for users to retrieve their own registrations.
- Implemented registration cancellation with ownership validation to prevent users from cancelling other users' registrations.

### 5. Django Admin
- Registered the `Event` and `Registration` models with Django Admin.
- Enabled event and registration record management through the administrative interface.

### 6. Database
- Configured SQLite as the development database.
- Created Django migrations for managing database schema changes.
- Used Django ORM for database operations and querying related records.

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the application welcome message. |
| GET | `/api/` | Returns API status information. |
| POST | `/api/register/` | Creates a new user account and returns an authentication token. |
| POST | `/api/auth/login/` | Authenticates a user and returns an authentication token. |
| GET | `/api/events/` | Retrieves the list of events. |
| GET | `/api/events/<event_id>/` | Retrieves details of a specific event. |
| POST | `/api/events/<event_id>/register/` | Registers the authenticated user for an event. |
| GET | `/api/my-registrations/` | Retrieves registrations belonging to the authenticated user. |
| DELETE | `/api/my-registrations/<registration_id>/` | Cancels a registration belonging to the authenticated user. |

### Authentication

Protected endpoints require a valid authentication token in the request header:

```http
Authorization: Token your_authentication_token
```

User registration and login return a token that can be used for subsequent authenticated requests.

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

Replace the placeholder with your Django secret key.

### 5. Apply database migrations

```bash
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

Events can be created and managed through the Django Admin interface.

## Project Status

**Completed — Core Requirements Implemented.**

The project implements the core requirements of the CodeAlpha Event Registration System, including event management, user authentication, event registration, registration retrieval, cancellation, and event capacity validation.

This project also serves as a practical reference for Django fundamentals, database models, migrations, ORM operations, URL routing, REST APIs, and token-based authentication.
