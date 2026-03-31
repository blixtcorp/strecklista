from app.models import db, User, Item, Transaction

def purchase_item(user_id, item_id):
    if not user_id or not item_id:
        return False, "Missing user or item"

    try:
        # Lock rows for update
        user = User.query.filter_by(id=user_id).with_for_update().first()
        item = Item.query.filter_by(id=item_id).with_for_update().first()

        if not user or not item:
            return False, "User or item not found"

        if item.stock <= 0:
            return False, "Out of stock"

        if user.balance < item.price:
            return False, "Insufficient balance"

        user.balance -= item.price
        item.stock -= 1

        transaction = Transaction(
            user_id=user.id,
            item_id=item.id,
            price_at_purchase = item.price
        )

        db.session.add(transaction)
        db.session.commit()

        return True, {
            "message": "Purchase successful",
            "new_balance": user.balance,
            "remaining_stock": item.stock
        }

    except:
        db.session.rollback()
        return False, "Something went wrong"