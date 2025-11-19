import os
import os.path as op

BASE_DIR = op.abspath(op.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "clave_super_secreta_para_flask"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or \
        "sqlite:///" + op.join(BASE_DIR, "gestor_passwords.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY") or "clave_super_secreta_para_jwt"
    JWT_ALGORITHM = "HS256"

