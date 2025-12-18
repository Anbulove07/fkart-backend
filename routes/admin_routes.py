from flask import Blueprint, request, jsonify, render_template
from services.food_service import create_food, update_food, delete_food
from services.user_service import create_user, list_users, delete_user
from services.auth_guard import admin_required

admin_bp = Blueprint("admin", __name__)

# =========================
# ADMIN UI PAGES (NO AUTH DECORATOR)
# =========================
# Auth for these pages is handled in JS using /me

@admin_bp.route("/admin")
def admin_ui():
    return render_template("admin_dashboard.html")

@admin_bp.route("/admin/users-ui")
def users_ui():
    return render_template("admin_users.html")

# =========================
# USER MANAGEMENT APIs (SECURED)
# =========================

@admin_bp.route("/admin/users", methods=["GET"])
@admin_required
def get_users():
    return jsonify(list_users())

@admin_bp.route("/admin/users", methods=["POST"])
@admin_required
def add_user():
    data = request.json
    return jsonify(create_user(
        email=data["email"],
        password=data["password"],
        role=data["role"],
        expiry=data["expiry"]
    ))

@admin_bp.route("/admin/users/<uid>", methods=["DELETE"])
@admin_required
def remove_user(uid):
    return jsonify(delete_user(uid))

# =========================
# FOOD MANAGEMENT APIs (SECURED)
# =========================

@admin_bp.route("/admin/food", methods=["POST"])
@admin_required
def add_food():
    try:
        return jsonify(create_food(request.json))
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@admin_bp.route("/admin/food/<food_id>", methods=["PUT"])
@admin_required
def edit_food(food_id):
    try:
        return jsonify(update_food(food_id, request.json))
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@admin_bp.route("/admin/food/<food_id>", methods=["DELETE"])
@admin_required
def remove_food(food_id):
    try:
        return jsonify(delete_food(food_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 400
