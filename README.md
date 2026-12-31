# CrossFit Cherry Creek – Fitness and Gym Management System

## Technology (as specified in BrainyBeam project details)
- Frontend: HTML5, CSS3, JavaScript
- Responsive design: Bootstrap 5
- Backend: Python 3.x with Django
- API: Django REST Framework (DRF)
- Database: SQLite
- IDE: Visual Studio Code

## Modules
Core pages, accounts, members, trainers, fitness programs, class schedules, reservations, attendance and progress tracking.

## Setup on Windows / VS Code
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Website: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/
REST API: http://127.0.0.1:8000/api/

Use the admin panel to add trainers, programs, classes and attendance records. Add trainers before creating classes.
This is an educational starter project. Before deployment, change SECRET_KEY, set DEBUG=False, configure ALLOWED_HOSTS and implement stronger role permissions.
