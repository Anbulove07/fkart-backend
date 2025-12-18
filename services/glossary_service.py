from services.firebase_service import db
from services.cart_service import normalize

def generate_glossary(user_id):
    cart_doc = db.collection("carts").document(user_id).get()
    if not cart_doc.exists:
        return {}

    cart = cart_doc.to_dict()
    glossary = {}

    for item in cart.get("items", {}).values():
        food_docs = db.collection("foods").where(
            "name", "==", item["food_name"]
        ).get()

        if not food_docs:
            continue

        food = food_docs[0].to_dict()
        qty = int(item["quantity"])

        for ing, meta in food["ingredients"].items():
            raw_value = float(meta["value"]) * qty
            raw_unit = meta["unit"]

            # 🔥 NORMALIZE EACH ENTRY FIRST
            value, unit = normalize(raw_value, raw_unit)

            if ing not in glossary:
                glossary[ing] = {"value": value, "unit": unit}
            else:
                glossary[ing]["value"] += value

    # 🔥 FINAL NORMALIZATION PASS
    for ing in glossary:
        v, u = normalize(glossary[ing]["value"], glossary[ing]["unit"])
        glossary[ing]["value"] = v
        glossary[ing]["unit"] = u

    print("FINAL GLOSSARY:", glossary)
    return glossary
