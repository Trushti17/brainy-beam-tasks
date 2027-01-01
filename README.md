# CrossFit Cherry Creek – Fitness and Gym Management

A Django project for a gym’s public pages, member accounts, class reservations, and fitness tracking. SQLite is the default development database. The Django application and `manage.py` are in `CrossFitCherryCreek/`.

## Roles in this starter

- Visitors can browse active trainers, programs, and classes.
- Members can register, manage their own profile, reserve classes, and record their own progress.
- Staff users can add and deactivate members, manage trainers, programs, and classes, and record and view attendance.
- Trainer records are currently managed by staff; separate trainer sign-in and trainer-owned schedules are not part of this Week 1 setup.
- A data migration seeds seven sample trainers; fitness program names and class titles use dropdowns for CrossFit Training, Yoga & Fitness, Strength Training, and Weight Loss.

## Windows quick start

Run these commands from the repository root in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path CrossFitCherryCreek\.env)) { Copy-Item CrossFitCherryCreek\.env.example CrossFitCherryCreek\.env }
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
Set-Location CrossFitCherryCreek
& $python manage.py migrate
& $python manage.py createsuperuser
& $python manage.py check
& $python manage.py test
& $python manage.py runserver
```

Open the site at <http://127.0.0.1:8000/> and Django Admin at <http://127.0.0.1:8000/admin/>.

## REST API

The browsable Django REST Framework API is available at `/api/`:

- `/api/programs/`
- `/api/trainers/`
- `/api/classes/`

Read requests are public. Only authenticated staff users can create, update, or delete API records.

## Configuration and uploads

The example environment file uses SQLite and a development-only secret key. Keep `.env` out of Git; use a unique `SECRET_KEY`, `DEBUG=False`, and appropriate `ALLOWED_HOSTS` before deployment. Local media uploads belong in `CrossFitCherryCreek/media/` and are ignored by Git.
