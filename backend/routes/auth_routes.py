from flask import Blueprint, request, jsonify, current_app
from database import db
from models.usuario import Usuario
from datetime import datetime, timedelta
import jwt

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

def crear_token(usuario: Usuario) -> str:
    payload = {
        "sub": str(usuario.id),      # <--- aquí
        "email": usuario.email,
        "exp": datetime.utcnow() + timedelta(hours=1),
        "iat": datetime.utcnow(),
    }

    token = jwt.encode(
        payload,
        current_app.config["JWT_SECRET_KEY"],
        algorithm=current_app.config["JWT_ALGORITHM"],
    )

    if isinstance(token, bytes):
        token = token.decode("utf-8")

    return token

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    nombre = data.get("nombre")
    email = data.get("email")
    password = data.get("password")

    if not nombre or not email or not password:
        return jsonify({"message": "Nombre, email y contraseña son obligatorios."}), 400

    existente = Usuario.query.filter_by(email=email).first()
    if existente:
        return jsonify({"message": "Ya existe un usuario con ese email."}), 400

    usuario = Usuario(nombre=nombre, email=email)
    usuario.set_password(password)

    db.session.add(usuario)
    db.session.commit()

    return jsonify({"message": "Usuario registrado con éxito."}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "Email y contraseña son obligatorios."}), 400

    usuario = Usuario.query.filter_by(email=email).first()

    if usuario is None or not usuario.check_password(password):
        return jsonify({"message": "Credenciales inválidas."}), 401

    token = crear_token(usuario)

    return jsonify({
        "token": token,
        "user": usuario.to_dict()
    }), 200
