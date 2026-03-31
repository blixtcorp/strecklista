from flask import Blueprint, render_template, session, redirect, url_for
from app.models import User, Item

main = Blueprint("main", __name__)

@main.route("/")
def index():
    # Show login page or user selection
    return render_template("login.html")


@main.route("/dashboard")
def dashboard():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("main.index"))

    user = User.query.get(user_id)
    items = Item.query.all()

    return render_template(
        "dashboard.html",
        user=user,
        items=items
    )