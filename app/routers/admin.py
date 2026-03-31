from flask import Blueprint, request, redirect, url_for
from app.models import db, User, Item

admin = Blueprint("admin", __name__)


@admin.route("/add_balance", methods=["POST"])
def add_balance():
    user_id = request.form.get("user_id")
    amount = float(request.form.get("amount", 0))

    user = User.query.get_or_404(user_id)
    user.balance += amount

    db.session.commit()

    return redirect(url_for("main.dashboard", user_id=user_id))


@admin.route("/add_item", methods=["POST"])
def add_item():
    name = request.form.get("name")
    price = float(request.form.get("price"))
    stock = int(request.form.get("stock"))

    item = Item(name=name, price=price, stock=stock)
    db.session.add(item)
    db.session.commit()

    return redirect(url_for("main.index"))

from flask import Blueprint, request, redirect, url_for, session
from app.services.users import create_user

admin = Blueprint("admin", __name__)

@admin.route("/create_user", methods=["POST"])
def create_user_route():
    # Only allow admins
    user_id = session.get("user_id")
    if not user_id:
        return "Unauthorized", 401

    from app.models import User
    current_user = User.query.get(user_id)
    if not current_user.is_admin:
        return "Forbidden", 403

    name = request.form.get("name")
    password = request.form.get("password")
    is_admin = request.form.get("is_admin") == "on"
    initial_balance = float(request.form.get("balance", 0.0))

    success, message = create_user(name, password, is_admin, initial_balance)

    if success:
        return redirect(url_for("main.index"))
    else:
        return message, 400