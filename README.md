# Learning Management System (LMS) - REST API

A backend REST API built with Django and Django REST Framework for managing users, courses and trainer profiles.

## Features
- User registration with role selection
- Token-based authentication
- Course management (create, list, view, update)
- Trainer profile view and update

## Tech Stack
Python, Django, Django REST Framework, SQLite

## Setup
1. Clone the repo: `git clone https://github.com/Shefeeq22/LMS.git`
2. Go into the folder: `cd LMS`
3. Install dependencies: `pip install django djangorestframework`
4. Run migrations: `python manage.py migrate`
5. Start the server: `python manage.py runserver`

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | /accounts/register/ | Register a user |
| POST | /accounts/token/ | Get auth token |
| GET | /accounts/me/ | Current user details |
| GET/PUT | /trainer/profile/<id>/ | View or update trainer profile |
| GET/POST | /courses/ | List or create courses |
| GET/PUT | /courses/<id>/ | View or update a course |

Full request examples are in `APIDOC.http`.
