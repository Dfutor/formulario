from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from database import db

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación 1:N con PasswordGuardada
    passwords = db.relationship("PasswordGuardada", backref="usuario", lazy=True)

    def set_password(self, password_plano: str):
        self.password_hash = generate_password_hash(password_plano)

    def check_password(self, password_plano: str) -> bool:
        return check_password_hash(self.password_hash, password_plano)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "creado_en": self.creado_en.isoformat() if self.creado_en else None,
        }
