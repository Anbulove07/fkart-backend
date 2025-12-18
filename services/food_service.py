
from services.firebase_service import db

def create_food(data):
    required = ["name", "price", "category", "ingredients"]

    for field in required:
        if field not in data:
            raise Exception(f"Missing field: {field}")

    if not isinstance(data["ingredients"], dict) or not data["ingredients"]:
        raise Exception("Ingredients cannot be empty")

    doc = {
        "name": data["name"],
        "price": data["price"],
        "category": data["category"],
        "ingredients": data["ingredients"]
    }

    ref = db.collection("foods").add(doc)
    return {"id": ref[1].id, "message": "Food created"}

def update_food(food_id, data):
    db.collection("foods").document(food_id).update(data)
    return {"message": "Food updated"}

def delete_food(food_id):
    db.collection("foods").document(food_id).delete()
    return {"message": "Food deleted"}

def list_foods():
    foods = []
    for doc in db.collection("foods").stream():
        data = doc.to_dict()
        data["id"] = doc.id
        foods.append(data)
    return foods
