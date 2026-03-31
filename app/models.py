from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    balance = db.Column(db.Float, default=0.0)

    transactions = db.relationship("Transaction", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.name} | balance={self.balance}>"



class Item(db.Model):
    __tablename__ = "items"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    transactions = db.relationship("Transaction", backref="item", lazy=True)

    def __repr__(self):
        return f"<Item {self.name} | stock={self.stock} | price={self.price}>"



class Transaction(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    item_id = db.Column(db.Integer, db.ForeignKey("items.id"), nullable=False)

    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    price_at_purchase = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"<Transaction user={self.user_id} item={self.item_id} at {self.timestamp}>"