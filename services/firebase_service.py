#
# import firebase_admin
# from firebase_admin import credentials, firestore, auth
#
# cred = credentials.Certificate("firebase/serviceAccountKey.json")
# firebase_admin.initialize_app(cred)
#
# db = firestore.client()
import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase only once
if not firebase_admin._apps:
    firebase_key = json.loads(os.environ["FIREBASE_KEY"])
    cred = credentials.Certificate(firebase_key)
    firebase_admin.initialize_app(cred)

db = firestore.client()
