from firebase_admin import auth
from services.firebase_service import db
from datetime import datetime

def verify_token(id_token):
    decoded = auth.verify_id_token(id_token)
    uid = decoded["uid"]

    user_doc = db.collection("users").document(uid).get()
    if not user_doc.exists:
        raise Exception("User not registered")

    user = user_doc.to_dict()

    # Expiry check
    if "expiry" in user:
        if datetime.now().date() > datetime.fromisoformat(user["expiry"]).date():
            raise Exception("User expired")

    return {
        "uid": uid,
        "email": user["email"],
        "role": user["role"]
    }
