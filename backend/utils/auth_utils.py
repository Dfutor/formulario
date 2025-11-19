from functools import wraps
from flask import request, jsonify, current_app, g
import jwt
from models.usuario import Usuario

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")

        if not auth_header.startswith("Bearer "):
            return jsonify({"message": "Token no proporcionado."}), 401

        token = auth_header.split(" ", 1)[1]

        try:
            print("=== DEBUG TOKEN ===")
            print("TOKEN:", token)
            print("JWT_SECRET_KEY:", current_app.config["JWT_SECRET_KEY"])
            print("JWT_ALGORITHM:", current_app.config["JWT_ALGORITHM"])
            print("==============")

            payload = jwt.decode(
                token,
                current_app.config["JWT_SECRET_KEY"],
                algorithms=[current_app.config["JWT_ALGORITHM"]],
            )
            usuario_id = payload.get("sub")

        except jwt.ExpiredSignatureError as e:
            print("ERROR TOKEN EXPIRADO:", repr(e))
            return jsonify({"message": "El token ha expirado."}), 401

        except jwt.InvalidTokenError as e:
            # 👈 CAMBIO IMPORTANTE: mostramos el detalle del error
            print("ERROR TOKEN INVALIDO:", repr(e))
            return jsonify({"message": f"Token inválido: {str(e)}"}), 401

        usuario = Usuario.query.get(int(usuario_id))  
        if usuario is None:
            return jsonify({"message": "Usuario no encontrado."}), 401

        g.current_user = usuario
        return f(*args, **kwargs)

    return decorated
