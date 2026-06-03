# Python CMS Outside Tasks

## Install

- Python 3.11 or newer
- Visual Studio Code
- Git
- MongoDB Compass

## Create Accounts

- GitHub for code upload
- MongoDB Atlas for cloud database
- Render for Python deployment

## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

Open `http://localhost:5000`.

## Learn for Report

- Flask routes
- Jinja templates
- Sessions and password hashing
- MongoDB collections
- PyMongo CRUD
- File upload handling
- Deployment environment variables

## Deploy on Render

Use these settings:

- Root directory: `python-cms-blog`
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn run:app`

Before deployment, add `gunicorn` to `requirements.txt` if Render asks for it.

Environment variables:

- `FLASK_SECRET_KEY`
- `MONGO_URI`
- `UPLOAD_FOLDER`
