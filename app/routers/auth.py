from flask import Blueprint, redirect, url_for, request

auth = Blueprint("auth", __name__)

@auth.route("/login", methods=["POST"])
def login():
    user_id = request.form.get("user_id")
    return redirect(url_for("main.dashboard", user_id=user_id))


@auth.route("/logout")
def logout():
    return redirect(url_for("main.index"))