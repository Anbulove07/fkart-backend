from flask import Blueprint, request, jsonify, render_template
from services.auth_guard import verify_token
from services.cart_service import add_to_cart, get_cart, clear_cart
from services.food_service import list_foods
from services.glossary_service import generate_glossary


user_bp = Blueprint("user", __name__)

from services.cart_service import get_cart_count

@user_bp.route("/api/cart/count")
def cart_count():
    token = request.headers.get("Authorization")
    user = verify_token(token)
    return jsonify({"count": get_cart_count(user["uid"])})


# =========================
# USER DASHBOARD UI
# =========================
@user_bp.route("/dashboard")
def dashboard():
    return render_template("user_dashboard.html")

# =========================
# CART PAGE UI (NO AUTH)
# =========================
@user_bp.route("/cart")
def cart_page():
    return render_template("cart.html")

# =========================
# FOODS API
# =========================
@user_bp.route("/foods", methods=["GET"])
def foods():
    return jsonify(list_foods())

# =========================
# ADD TO CART API (SECURED)
# =========================
@user_bp.route("/api/cart/add", methods=["POST"])
def cart_add():
    token = request.headers.get("Authorization")
    user = verify_token(token)

    data = request.json
    return jsonify(add_to_cart(
        user_id=user["uid"],
        food_id=data["food_id"],
        qty=data["quantity"]
    ))

# =========================
# VIEW CART API (SECURED)
# =========================
@user_bp.route("/api/cart", methods=["GET"])
def cart_api():
    token = request.headers.get("Authorization")
    user = verify_token(token)
    return jsonify(get_cart(user["uid"]))


@user_bp.route("/api/cart/clear", methods=["POST"])
def cart_clear():
    token = request.headers.get("Authorization")
    user = verify_token(token)
    return jsonify(clear_cart(user["uid"]))


@user_bp.route("/bill")
def bill_page():
    return render_template("bill.html")


@user_bp.route("/api/bill")
def bill_api():
    token = request.headers.get("Authorization")
    user = verify_token(token)
    return jsonify(generate_glossary(user["uid"]))

