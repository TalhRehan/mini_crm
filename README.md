# MiniCRM — Lead Tracker System

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_leads   # optional demo data
python manage.py runserver
```

Visit `http://127.0.0.1:8000` and sign in.

## Features

- Dashboard with live lead counts by status
- Lead listing with filter by status, source, date range, and search
- Full CRUD for leads
- Internal notes / activity log per lead (one-to-many)
- Login-protected — all routes require authentication

## Project Structure

```
mini-crm/
├── crm_project/        # Django project config
├── leads/              # Core app — models, views, forms, urls
│   └── management/
│       └── commands/   # seed_leads command
├── templates/          # All HTML templates
│   ├── auth/
│   └── leads/
├── static/
│   └── css/
├── requirements.txt
└── manage.py
```
