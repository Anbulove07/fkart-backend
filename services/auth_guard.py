from functools import wraps
from flask import request, jsonify
from services.auth_service import verify_token
from firebase_admin import auth
from services.firebase_service import db
from datetime import date
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization")
        print("TOKEN RECEIVED:", token)

        try:
            user = verify_token(token)
            print("USER DATA:", user)

            if user["role"] != "admin":
                return jsonify({"error": "Admin only"}), 403

            return f(*args, **kwargs)
        except Exception as e:
            print("AUTH ERROR:", str(e))
            return jsonify({"error": str(e)}), 401
    return wrapper



from datetime import date

class UserExpired(Exception):
    pass

def verify_token(token):
    if not token:
        raise Exception("Missing token")

    decoded = auth.verify_id_token(token)

    user_doc = db.collection("users").document(decoded["uid"]).get()
    if not user_doc.exists:
        raise Exception("User not found")

    user = user_doc.to_dict()
    user["uid"] = decoded["uid"]

    expiry = user.get("expiry")
    if expiry and date.today().isoformat() > expiry:
        raise UserExpired("User expired")

    return user
