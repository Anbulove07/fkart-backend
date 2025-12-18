from services.firebase_service import db
from firebase_admin import auth
from datetime import datetime

def create_user(email, password, role, expiry):
    user = auth.create_user(email=email, password=password)

    db.collection("users").document(user.uid).set({
        "email": email,
        "role": role,
        "expiry": expiry,
        "created_at": datetime.utcnow().isoformat()
    })

    return {"message": "User created", "uid": user.uid}

def list_users():
    users = []
    for doc in db.collection("users").stream():
        data = doc.to_dict()
        data["uid"] = doc.id
        users.append(data)
    return users

def delete_user(uid):
    auth.delete_user(uid)
    db.collection("users").document(uid).delete()
    return {"message": "User deleted"}
