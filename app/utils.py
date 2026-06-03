import re
from functools import wraps

from bson import ObjectId
from flask import flash, redirect, session, url_for
from werkzeug.utils import secure_filename


def slugify(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "blog"


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please login to continue.", "error")
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped_view


def object_id(value):
    if ObjectId.is_valid(value):
        return ObjectId(value)

    return None


def allowed_image(filename):
    safe_name = secure_filename(filename)
    return "." in safe_name and safe_name.rsplit(".", 1)[1].lower() in {"png", "jpg", "jpeg", "gif", "webp"}
