import os
import json
import firebase_admin
from firebase_admin import credentials, firestore, db

FIREBASE_SERVICE_ACCOUNT = os.environ.get("FIREBASE_SERVICE_ACCOUNT")
if FIREBASE_SERVICE_ACCOUNT:
    cred = credentials.Certificate(json.loads(FIREBASE_SERVICE_ACCOUNT))
else:
    cred = credentials.Certificate("serviceAccountKey.json")

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://mi-proyecto-angular-fastapi-default-rtdb.firebaseio.com"
})

firestore_db = firestore.client()
realtime_db = db