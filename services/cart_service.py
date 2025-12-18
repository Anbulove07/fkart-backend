from services.firebase_service import db


from services.firebase_service import db

def add_to_cart(user_id, food_id, qty):
    cart_ref = db.collection("carts").document(user_id)
    cart = cart_ref.get().to_dict() or {"items": {}}

    if food_id in cart["items"]:
        cart["items"][food_id]["quantity"] += qty
    else:
        food = db.collection("foods").document(food_id).get().to_dict()
        cart["items"][food_id] = {
            "food_name": food["name"],
            "price": food["price"],
            "quantity": qty
        }

    cart_ref.set(cart)
    return {"message": "Added to cart"}


def get_cart(user_id):
    cart = db.collection("carts").document(user_id).get().to_dict()
    if not cart:
        return {"items": []}

    items = []
    for v in cart["items"].values():
        items.append({
            "food_name": v["food_name"],
            "quantity": v["quantity"],
            "subtotal": v["price"] * v["quantity"]
        })

    return {"items": items}


def clear_cart(user_id):
    db.collection("carts").document(user_id).delete()
    return {"message": "Cart cleared"}


def get_cart_count(user_id):
    cart_doc = db.collection("carts").document(user_id).get()
    if not cart_doc.exists:
        return 0

    cart = cart_doc.to_dict()
    return sum(item["quantity"] for item in cart.get("items", {}).values())


def generate_glossary(user_id):
    cart = db.collection("carts").document(user_id).get().to_dict()
    if not cart or "items" not in cart:
        return {}

    glossary = {}

    for item in cart["items"].values():
        food_docs = db.collection("foods").where(
            "name", "==", item["food_name"]
        ).get()

        if not food_docs:
            continue

        food = food_docs[0].to_dict()
        qty = item["quantity"]

        for ing, meta in food["ingredients"].items():
            value = meta["value"] * qty
            unit = meta["unit"]

            if ing not in glossary:
                glossary[ing] = {
                    "value": value,
                    "unit": unit
                }
            else:
                glossary[ing]["value"] += value

    return glossary


def normalize_unit(value, unit):
    if unit == "ml" and value >= 1000:
        return value / 1000, "l"

    if unit == "g" and value >= 1000:
        return value / 1000, "kg"

    return value, unit


def normalize(value, unit):
    if not unit:
        return value, unit

    # 🔥 sanitize unit
    u = unit.strip().lower()

    # gram → kg
    if u in ["g", "gram", "grams"]:
        if value >= 1000:
            return round(value / 1000, 2), "kg"
        return round(value, 2), "g"

    # ml → l
    if u in ["ml", "millilitre", "milliliter"]:
        if value >= 1000:
            return round(value / 1000, 2), "l"
        return round(value, 2), "ml"

    # already large units
    if u in ["kg", "kilogram", "kilograms"]:
        return round(value, 2), "kg"

    if u in ["l", "litre", "liter"]:
        return round(value, 2), "l"

    # pcs / numbers → no conversion
    return round(value, 2), u
