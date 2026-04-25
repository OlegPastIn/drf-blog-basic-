# Blog API

Educational REST API for a blog built with Django REST Framework.

The API includes CRUD for categories, tags and posts, filtering posts by status/tag/category, soft delete posts.

## Tech Stack
- Python
- Django
- Django REST Framework
- drf-spectacular
- PostgreSQL


## Features
- CRUD for categories
- CRUD for tags
- CRUD for posts
- Post filtering by status
- Post filtering by category slug
- Post filtering by tag slug
- Soft delete for posts.
- Swagger/OpenAPI schema.

## Models
### Category
- name
- slug
- uuid

### Tag
- name
- slug
- uuid

### Post
- title
- slug
- uuid
- text
- status (`draft`, `published`, `hidden`)
- category
- tags
- created_at
- updated_at
- published_at
- hidden_at

## Business Logic

By default, the posts list returns only published posts.
Posts can be filtered by:
- status
- category slug
- tag slug

Some filtering examples:
- `GET /posts/?status=published`
- `GET /posts/?category=django`
- `GET /posts/?tags=drf`

Also, here is a soft delete for posts. After soft delete status will change to `hidden`, and `hidden_at` is filled with current timestamp. The record remains in the database.

Status transitions affect timestamps:
- `published` -> sets `published_at`
- `hidden` -> sets `hidden_at` and resets `published_at`
- `draft` -> resets `published_at` and `hidden_at` timestamps


## API Endpoints

### Categories
- `GET /categories/`
- `POST /categories/`
- `GET /categories/<uuid>/`
- `PATCH /categories/<uuid>/`
- `DELETE /categories/<uuid>/`

### Tags
- `GET /tags/`
- `POST /tags/`
- `GET /tags/<uuid>/`
- `PATCH /tags/<uuid>/`
- `DELETE /tags/<uuid>/`

### Posts
- `GET /posts/`
- `POST /posts/`
- `GET /posts/<uuid>/`
- `PATCH /posts/<uuid>/`
- `DELETE /posts/<uuid>/`

## Installation
```bash
git clone https://github.com/OlegPastIn/drf-blog-basic-
cd drf-blog
python -m venv .venv
source .venv/bin/activate
```

Or instead of `source .venv/bin/activate` for Windows you should use `.venv\Scripts\activate`

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## API Documentation
For API documentation I've used `drf-spectacular`, you can access this documentation with these endpoints:
- `api/schema/`
- `api/docs`

Swagger/OpenAPI documentation will be available after running the server.

## Some notes
This is my first mini-project as a beginner. I would be glad to hear what I should improve to become better.
