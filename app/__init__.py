from flask import Flask
from .models import db

from .routers.main import main
from .routers.auth import auth
from .routers.api import api
from .routers.admin import admin

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "dev-key-change-this"

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(admin, url_prefix="/admin")

    db.init_app(app)

    with app.app_context():
        db.create_all()  # creates tables if they don't exist

    return app