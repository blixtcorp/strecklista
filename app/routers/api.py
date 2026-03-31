from flask import Blueprint, request, jsonify
from app.services.purchase import purchase_item

api = Blueprint("api", __name__)

@api.route("/purchase", methods=["POST"])
def purchase():
    data = request.get_json()

    user_id = data.get("user_id")
    item_id = data.get("item_id")

    success, message = purchase_item(user_id, item_id)

    return jsonify({
        "success": success,
        "message": message
    })