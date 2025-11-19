from flask import Blueprint, request, jsonify, g
from database import db
from models.password_guardada import PasswordGuardada
from utils.auth_utils import token_required
from utils.crypto_utils import cifrar_password, descifrar_password

passwords_bp = Blueprint("passwords", __name__, url_prefix="/api/passwords")

@passwords_bp.route("", methods=["GET"])
@token_required
def listar_passwords():
    usuario = g.current_user
    passwords = PasswordGuardada.query.filter_by(usuario_id=usuario.id).all()

    resultado = []
    for pwd in passwords:
        try:
            password_plana = descifrar_password(pwd.password_cifrada)
        except Exception:
            password_plana = None
        resultado.append(
            pwd.to_dict(
                incluir_password_descifrada=True,
                password_descifrada=password_plana,
            )
        )

    return jsonify(resultado), 200

@passwords_bp.route("", methods=["POST"])
@token_required
def crear_password():
    usuario = g.current_user
    data = request.get_json() or {}

    plataforma = data.get("plataforma")
    usuario_plataforma = data.get("usuario_plataforma")
    password_plana = data.get("password")
    notas = data.get("notas")

    if not plataforma or not usuario_plataforma or not password_plana:
        return jsonify({"message": "Plataforma, usuario y contraseña son obligatorios."}), 400

    password_cifrada = cifrar_password(password_plana)

    nueva = PasswordGuardada(
        usuario_id=usuario.id,
        plataforma=plataforma,
        usuario_plataforma=usuario_plataforma,
        password_cifrada=password_cifrada,
        notas=notas,
    )

    db.session.add(nueva)
    db.session.commit()

    try:
        password_plana_descifrada = descifrar_password(nueva.password_cifrada)
    except Exception:
        password_plana_descifrada = None

    return (
        jsonify(
            nueva.to_dict(
                incluir_password_descifrada=True,
                password_descifrada=password_plana_descifrada,
            )
        ),
        201,
    )

@passwords_bp.route("/<int:password_id>", methods=["PUT"])
@token_required
def actualizar_password(password_id):
    usuario = g.current_user
    data = request.get_json() or {}

    password = PasswordGuardada.query.filter_by(
        id=password_id, usuario_id=usuario.id
    ).first()

    if password is None:
        return jsonify({"message": "Contraseña no encontrada."}), 404

    plataforma = data.get("plataforma")
    usuario_plataforma = data.get("usuario_plataforma")
    password_plana = data.get("password")
    notas = data.get("notas")

    if plataforma:
        password.plataforma = plataforma
    if usuario_plataforma:
        password.usuario_plataforma = usuario_plataforma
    if notas is not None:
        password.notas = notas
    if password_plana:
        password.password_cifrada = cifrar_password(password_plana)

    db.session.commit()

    try:
        password_plana_descifrada = descifrar_password(password.password_cifrada)
    except Exception:
        password_plana_descifrada = None

    return jsonify(
        password.to_dict(
            incluir_password_descifrada=True,
            password_descifrada=password_plana_descifrada,
        )
    ), 200

@passwords_bp.route("/<int:password_id>", methods=["DELETE"])
@token_required
def eliminar_password(password_id):
    usuario = g.current_user

    password = PasswordGuardada.query.filter_by(
        id=password_id, usuario_id=usuario.id
    ).first()

    if password is None:
        return jsonify({"message": "Contraseña no encontrada."}), 404

    db.session.delete(password)
    db.session.commit()

    return jsonify({"message": "Contraseña eliminada."}), 200
