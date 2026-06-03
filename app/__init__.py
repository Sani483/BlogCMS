from flask import Flask

from .auth import auth_bp
from .blogs import blogs_bp
from .config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(auth_bp)
    app.register_blueprint(blogs_bp)

    return app
