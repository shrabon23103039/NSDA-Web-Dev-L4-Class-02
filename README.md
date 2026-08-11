# 🏫 School Management System

>A beginner-friendly Django School Management System for managing Students and Teachers. This project includes a modern responsive UI for viewing Students and Teachers, a simple landing page, and the built-in Django Admin for full data management.

## ✨ Features

### Student Management
- List and view students via a responsive dashboard (`/school/students/`).
- Search students using the search box on the students page.
- Refresh Data button to reload the table view.

### Teacher Management
- List and view teachers via a responsive dashboard (`/school/teachers/`).
- Search teachers using the search box on the teachers page.

### Django Admin
- Full Django Admin site available at `/admin/` for creating, editing and deleting `Student` and `Teacher` records.
- Admin includes the normal search, filters, pagination and permissions.

### User Interface
- Modern dark-themed, responsive HTML/CSS UI for public pages (landing, students, teachers).
- Mobile-friendly tables with horizontal scrolling and readable layout.

## 🖥️ Screens / Pages

`/` → Landing page (links to students and teachers)

`/school/students/` → Student dashboard / table

`/school/teachers/` → Teacher dashboard / table

`/admin/` → Django Admin

## 🗃️ Data Models

The project includes two primary models: `Student` and `Teacher` (fields taken directly from `school/models.py`).

Student fields:
- `first_name` (CharField)
- `last_name` (CharField)
- `student_id` (CharField, unique)
- `email` (EmailField)
- `phone_number` (CharField)
- `department` (CharField)
- `date_of_birth` (DateField)
- `gender` (CharField — choices)
- `address` (TextField)
- `cgpa` (DecimalField)
- `semester` (CharField — choices)
- `admission_year` (IntegerField)
- `blood_group` (CharField — choices)
- `guardian_name` (CharField)
- `guardian_phone` (CharField)
- `created_at` (DateTimeField)

Teacher fields:
- `first_name` (CharField)
- `last_name` (CharField)
- `teacher_id` (CharField, unique)
- `email` (EmailField)
- `phone_number` (CharField)
- `department` (CharField)
- `designation` (CharField — choices)
- `specialization` (CharField)
- `joining_date` (DateField)
- `gender` (CharField — choices)
- `office_room` (CharField)
- `salary` (DecimalField)
- `address` (TextField)
- `created_at` (DateTimeField)

## 🛠️ Technologies Used
- Python
- Django (6.1, project generated with Django 6.1)
- HTML
- CSS
- JavaScript
- SQLite (local development database)

## 📁 Project Structure (simplified)

```
project/
├── core/                # Django project settings and urls
├── school/              # Django app (models, views, admin, templates)
│   ├── templates/
│   │   ├── admin/
│   │   └── school/
│   └── static/
├── db.sqlite3
├── manage.py
├── seed.py              # helper to populate sample data
├── requirements.txt     # (empty in this workspace)
└── README.md
```

## 🚀 Installation (Windows)

Follow these steps to run the project locally on Windows. These commands assume you are in the project root (where `manage.py` lives).

1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd PROJECT_FOLDER
```

2. Create a Python virtual environment

```powershell
python -m venv env
# PowerShell
env\Scripts\Activate.ps1
# or cmd
env\Scripts\activate.bat
```

3. Install dependencies

The repository's `requirements.txt` is currently empty. Install Django 6.1 (used by this project):

```powershell
pip install Django==6.1
# or, if you add packages to requirements.txt later:
pip install -r requirements.txt
```

4. Apply migrations

```powershell
python manage.py migrate
```

5. (Optional) Populate sample data

```powershell
python seed.py
```

6. Create a superuser (for `/admin/`)

```powershell
python manage.py createsuperuser
```

7. Run the development server (port 8000)

```powershell
python manage.py runserver
# Open http://127.0.0.1:8000/ in your browser
```

## ✅ Quick checks
- Landing page: http://127.0.0.1:8000/
- Students: http://127.0.0.1:8000/school/students/
- Teachers: http://127.0.0.1:8000/school/teachers/
- Admin: http://127.0.0.1:8000/admin/

## Notes
- The project is configured for local development with SQLite and `DEBUG=True` in `core/settings.py`.
- I documented only the features present in the repository — no features were invented.

If you want, I can:
- Add `requirements.txt` entries (e.g., pin Django) for reproducible installs, or
- Improve the README with screenshots and contribution guidelines.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
