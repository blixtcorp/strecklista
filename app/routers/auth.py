from flask import Blueprint, request, redirect, url_for, session
from werkzeug.security import check_password_hash
from app.models import User

auth = Blueprint("auth", __name__)

@auth.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    user = User.query.filter_by(name=username).first()

    if not user or not check_password_hash(user.password_hash, password):
        return "Invalid credentials", 401

    session["user_id"] = user.id
    return redirect(url_for("main.dashboard", user_id=user.id))

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.index"))