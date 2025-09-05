# firebase_config.py
import os
import json
import urllib.request
import firebase_admin
from firebase_admin import credentials, auth, storage
from dotenv import load_dotenv


load_dotenv()

# Intentar inicializar Firebase solo si no está ya inicializado
if not firebase_admin._apps:
    firebase_url = os.getenv("FIREBASE_CREDENTIALS_PATH")
    BUCKET_NAME = os.getenv("FIREBASE_BUCKET")

    if firebase_url:
        # Desde URL (Azure, AWS, etc.)
        with urllib.request.urlopen(firebase_url) as response:
            cred_data = json.load(response)
        cred = credentials.Certificate(cred_data)
    else:
        # Desde archivo local
        cred_path = os.getenv("FIREBASE_CREDENTIALS", "firebase_credentials.json")
        cred = credentials.Certificate(cred_path)

    firebase_admin.initialize_app(cred, {"storageBucket": BUCKET_NAME})


# Funciones globales
def verify_firebase_token(token: str):
    """Verifica un token de Firebase y retorna el email."""
    decoded_token = auth.verify_id_token(token)
    return decoded_token.get("email")


def get_bucket():
    """Obtiene el bucket de Firebase Storage."""
    return storage.bucket()
