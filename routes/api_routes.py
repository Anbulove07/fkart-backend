from flask import Blueprint, request, jsonify
from services.food_service import list_foods

api_bp = Blueprint("api", __name__)

@api_bp.route("/foods", methods=["GET"])
def foods():
    category = request.args.get("category")
    search = request.args.get("search")
    return jsonify(list_foods(category, search))
