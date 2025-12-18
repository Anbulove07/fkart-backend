from flask import Blueprint, request, jsonify, render_template
from services.auth_guard import verify_token,UserExpired

auth_bp = Blueprint("auth", __name__)

# =========================
# LOGIN PAGE (UI)
# =========================
@auth_bp.route("/login")
def login_page():
    return render_template("login.html")

# =========================
# WHO AM I (ROLE CHECK)
# =========================
@auth_bp.route("/me", methods=["GET"])
def me():
    token = request.headers.get("Authorization")
    # user = verify_token(token)
    # return jsonify(user)

    try:
        user = verify_token(token)
        return jsonify(user)
    except UserExpired:
        return jsonify({"expired": True}), 403
    except Exception:
        return jsonify({"error": "Invalid session"}), 401
