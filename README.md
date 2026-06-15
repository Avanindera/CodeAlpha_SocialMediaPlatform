Mini Social — Minimal Django Social App

This is a minimal social media demo built with Django: user profiles, posts (text + images), comments, likes, and a follow system.

Features
- User signup / login
- Create posts with optional images
- Comment on posts
- Like posts
- Follow/unfollow users

Quick start
1. Create and activate virtualenv

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Demo credentials
- username: demo
- password: demo123

Notes
- Media uploads are saved to the `media/` directory (development only).
# Mini Social App

This is a minimal Django-based social media demo implementing:

- User profiles
- Posts & comments
- Like and follow system (AJAX)

Quick start:

1. Create a virtual environment and install requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run migrations and start server:

```powershell
python manage.py migrate
python manage.py runserver
```

3. Visit http://127.0.0.1:8000/
