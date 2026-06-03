from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from .db import get_db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("All fields are required.", "error")
            return render_template("auth/register.html")

        db = get_db()
        if db.users.find_one({"email": email}):
            flash("Email is already registered.", "error")
            return render_template("auth/register.html")

        result = db.users.insert_one(
            {
                "name": name,
                "email": email,
                "password": generate_password_hash(password),
                "role": "author",
            }
        )
        session["user_id"] = str(result.inserted_id)
        session["user_name"] = name
        flash("Account created successfully.", "success")
        return redirect(url_for("blogs.dashboard"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().users.find_one({"email": email})

        if not user or not check_password_hash(user["password"], password):
            flash("Invalid email or password.", "error")
            return render_template("auth/login.html")

        session["user_id"] = str(user["_id"])
        session["user_name"] = user["name"]
        flash("Logged in successfully.", "success")
        return redirect(url_for("blogs.dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect(url_for("blogs.home"))
