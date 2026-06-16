# Django Day1

A simple Django blog application with posts, categories, tags, and comments.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Routes

| URL | View |
|---|---|
| `/` | Home page (latest 3 posts) |
| `/posts/` | Post list |
| `/posts/create/` | Create post |
| `/posts/<id>/` | Post detail |
| `/posts/<id>/edit/` | Edit post |
| `/posts/<id>/delete/` | Delete post |
| `/admin/` | Django admin |

## Models

- **Post** — title, author, content, image, category, tags, created_at
- **Category** — name
- **Tag** — name
- **Comment** — author, content, post (FK), created_at
