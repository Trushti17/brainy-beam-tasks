# CrossFit Cherry Creek – Fitness and Gym Management System

## Technology
- Frontend: HTML, CSS, Bootstrap 5, JavaScript
- Backend: Python and Django
- Database: MySQL (SQLite fallback for initial local setup)
- IDE: Visual Studio Code
- Version control: Git and GitHub

## Setup
1. Install Python 3.10+ and MySQL if using MySQL.
2. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
3. Install packages: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and enter your MySQL credentials.
   - To use SQLite for a quick first run, leave `DB_NAME` unset in `.env`.
5. Create the MySQL database if using MySQL:
   `CREATE DATABASE crossfit_cherry_creek CHARACTER SET utf8mb4;`
6. Run:
   `python manage.py makemigrations`
   `python manage.py migrate`
   `python manage.py createsuperuser`
   `python manage.py runserver`
7. Open `http://127.0.0.1:8000/` and admin at `http://127.0.0.1:8000/admin/`.

## Notes
This is a learning-project starter implementation. Use Django Admin to add trainers, fitness programs, classes, and attendance records. Create a superuser and use `/admin/` for administration. Review permissions and booking rules before deploying publicly. Do not commit `.env`, real passwords, or production secret keys.
