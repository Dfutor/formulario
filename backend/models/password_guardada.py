from datetime import datetime
from database import db

class PasswordGuardada(db.Model):
    __tablename__ = "passwords_guardadas"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    plataforma = db.Column(db.String(100), nullable=False)
    usuario_plataforma = db.Column(db.String(100), nullable=False)
    password_cifrada = db.Column(db.String(255), nullable=False)
    notas = db.Column(db.Text, nullable=True)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self, incluir_password_descifrada=False, password_descifrada=None):
        data = {
            "id": self.id,
            "usuario_id": self.usuario_id,
            "plataforma": self.plataforma,
            "usuario_plataforma": self.usuario_plataforma,
            "notas": self.notas,
            "creado_en": self.creado_en.isoformat() if self.creado_en else None,
        }
        if incluir_password_descifrada and password_descifrada is not None:
            data["password"] = password_descifrada
        return data
