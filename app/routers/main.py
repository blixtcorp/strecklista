from flask import Blueprint, render_template
from app.models import User, Item

main = Blueprint("main", __name__)

@main.route("/")
def index():
    users = User.query.all()
    return render_template("login.html", users=users)


@main.route("/dashboard/<int:user_id>")
def dashboard(user_id):
    user = User.query.get_or_404(user_id)
    items = Item.query.all()

    return render_template(
        "dashboard.html",
        user=user,
        items=items
    )