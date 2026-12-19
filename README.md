# Django Task Manager

Django task manager with user login, task CRUD and status filters. Each user sees only their own tasks.

## Features
- Log in with Django's built-in authentication
- Add, complete and delete tasks
- Filter by status with `?status=todo` or `?status=done`

## How to use
These are the app files. Drop them into a Django project (tested with Django 6.1 on Python 3.13):

```
django-admin startproject mysite && cd mysite
python manage.py startapp tasks
# copy models.py, views.py, urls.py and the templates/ folder from this repo into tasks/
```

In `mysite/settings.py` add `"tasks"` to `INSTALLED_APPS` and set `LOGIN_REDIRECT_URL = "/tasks/"`. In `mysite/urls.py` add:

```
path("accounts/", include("django.contrib.auth.urls")),
path("tasks/", include("tasks.urls")),
```

```
python manage.py makemigrations tasks
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/accounts/login/ and log in.
