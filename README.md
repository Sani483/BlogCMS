# Python CMS Blog Project

This is the Python version of the CMS Blog Project. It uses Flask, MongoDB, Jinja templates, and server-rendered pages so you can build and explain the project as a Python developer.

## Features

- Register and login
- Password hashing with Werkzeug
- Flask session authentication
- Protected dashboard
- Create, edit, publish, and delete blogs
- Public blog listing and blog details pages
- Image upload with local storage
- MongoDB collections for users, blogs, and comments
- Simple drag-and-drop section builder on the blog editor

## Tech Stack

| Layer | Technology |
| --- | --- |
| Web Framework | Flask |
| Templates | Jinja2 |
| Database | MongoDB |
| Database Driver | PyMongo |
| Auth | Flask sessions |
| Styling | CSS |
| Uploads | Werkzeug secure filenames |

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash


```

Install packages:

```bash
pip install -r requirements.txt
```

Create `.env` from `.env.example`:

```bash
copy .env.example .env
```

Run the app:

```bash
python run.py
```

Open:

```text
http://localhost:5000
```

## MongoDB

Use MongoDB Compass or MongoDB Atlas. Add your database connection string to `.env`:

```text
MONGO_URI=mongodb://127.0.0.1:27017/cms_blog_python
```

## Main Routes

| Route | Purpose |
| --- | --- |
| `/` | Homepage |
| `/blogs` | Public blog list |
| `/blogs/<slug>` | Blog details |
| `/register` | Create account |
| `/login` | Login |
| `/logout` | Logout |
| `/dashboard` | Admin dashboard |
| `/dashboard/blogs/new` | Create blog |
| `/dashboard/blogs/<id>/edit` | Edit blog |
| `/dashboard/blogs/<id>/delete` | Delete blog |

## Outside Work

- Install Python 3.11+
- Install MongoDB Compass
- Create MongoDB Atlas account for cloud database
- Create GitHub repository
- Deploy on Render as a Python web service
- Add screenshots to your final report
