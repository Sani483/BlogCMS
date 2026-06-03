from datetime import datetime, timezone
from pathlib import Path

from bson import ObjectId
from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

from .db import get_db
from .utils import allowed_image, login_required, object_id, slugify

blogs_bp = Blueprint("blogs", __name__)


@blogs_bp.route("/")
def home():
    latest_blogs = list(
        get_db()
        .blogs.find({"status": "published"})
        .sort("created_at", -1)
        .limit(3)
    )
    return render_template("public/home.html", blogs=latest_blogs)


@blogs_bp.route("/about")
def about():
    return render_template("public/about.html")


@blogs_bp.route("/contact")
def contact():
    return render_template("public/contact.html")


@blogs_bp.route("/blogs")
def blog_list():
    blogs = list(get_db().blogs.find({"status": "published"}).sort("created_at", -1))
    return render_template("public/blog_list.html", blogs=blogs)


@blogs_bp.route("/blogs/<slug>")
def blog_detail(slug):
    blog = get_db().blogs.find_one({"slug": slug, "status": "published"})

    if not blog:
        flash("Blog not found.", "error")
        return redirect(url_for("blogs.blog_list"))

    return render_template("public/blog_detail.html", blog=blog)


@blogs_bp.route("/dashboard")
@login_required
def dashboard():
    blogs = list(get_db().blogs.find().sort("created_at", -1))
    return render_template("dashboard/index.html", blogs=blogs)


@blogs_bp.route("/dashboard/blogs/new", methods=["GET", "POST"])
@login_required
def create_blog():
    if request.method == "POST":
        blog_id = save_blog()
        flash("Blog created successfully.", "success")
        return redirect(url_for("blogs.edit_blog", blog_id=blog_id))

    return render_template("dashboard/editor.html", blog=None, sections=[])


@blogs_bp.route("/dashboard/blogs/<blog_id>/edit", methods=["GET", "POST"])
@login_required
def edit_blog(blog_id):
    db = get_db()
    blog_object_id = object_id(blog_id)
    blog = db.blogs.find_one({"_id": blog_object_id}) if blog_object_id else None

    if not blog:
        flash("Blog not found.", "error")
        return redirect(url_for("blogs.dashboard"))

    if request.method == "POST":
        save_blog(blog_object_id)
        flash("Blog updated successfully.", "success")
        return redirect(url_for("blogs.dashboard"))

    return render_template("dashboard/editor.html", blog=blog, sections=blog.get("sections", []))


@blogs_bp.route("/dashboard/blogs/<blog_id>/delete", methods=["POST"])
@login_required
def delete_blog(blog_id):
    blog_object_id = object_id(blog_id)

    if blog_object_id:
        get_db().blogs.delete_one({"_id": blog_object_id})
        flash("Blog deleted.", "success")

    return redirect(url_for("blogs.dashboard"))


def save_blog(blog_id=None):
    db = get_db()
    title = request.form.get("title", "").strip()
    excerpt = request.form.get("excerpt", "").strip()
    content = request.form.get("content", "").strip()
    status = request.form.get("status", "draft")
    cover_image = request.form.get("cover_image", "").strip()
    sections = build_sections()

    if request.files.get("image") and request.files["image"].filename:
        cover_image = save_image(request.files["image"])

    now = datetime.now(timezone.utc)
    data = {
        "title": title,
        "excerpt": excerpt,
        "content": content,
        "status": status,
        "cover_image": cover_image,
        "sections": sections,
        "updated_at": now,
    }

    if blog_id:
        db.blogs.update_one({"_id": blog_id}, {"$set": data})
        return str(blog_id)

    slug = unique_slug(title)
    data.update(
        {
            "slug": slug,
            "author_id": ObjectId(session["user_id"]),
            "author_name": session.get("user_name", "Author"),
            "created_at": now,
        }
    )
    result = db.blogs.insert_one(data)
    return str(result.inserted_id)


def unique_slug(title):
    db = get_db()
    base_slug = slugify(title)
    slug = base_slug
    counter = 2

    while db.blogs.find_one({"slug": slug}):
        slug = f"{base_slug}-{counter}"
        counter += 1

    return slug


def save_image(file):
    if not allowed_image(file.filename):
        flash("Only image files are allowed.", "error")
        return ""

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"])
    upload_folder.mkdir(parents=True, exist_ok=True)
    filename = f"{datetime.now(timezone.utc).timestamp():.0f}-{secure_filename(file.filename)}"
    file.save(upload_folder / filename)
    return url_for("static", filename=f"uploads/{filename}")


def build_sections():
    section_types = request.form.getlist("section_type[]")
    section_contents = request.form.getlist("section_content[]")
    sections = []

    for index, section_type in enumerate(section_types):
        content = section_contents[index].strip() if index < len(section_contents) else ""
        if content:
            sections.append({"type": section_type, "content": content})

    return sections
