import base64
import hashlib
from cryptography.fernet import Fernet
from flask import current_app

def _get_fernet():
    """
    Genera un objeto Fernet a partir de JWT_SECRET_KEY.
    Solo con fines académicos.
    """
    secret = current_app.config["JWT_SECRET_KEY"].encode("utf-8")
    key = hashlib.sha256(secret).digest()          # 32 bytes
    key_b64 = base64.urlsafe_b64encode(key)        # lo que espera Fernet
    return Fernet(key_b64)

def cifrar_password(password_plana: str) -> str:
    f = _get_fernet()
    token = f.encrypt(password_plana.encode("utf-8"))
    return token.decode("utf-8")

def descifrar_password(password_cifrada: str) -> str:
    f = _get_fernet()
    texto_plano = f.decrypt(password_cifrada.encode("utf-8"))
    return texto_plano.decode("utf-8")
