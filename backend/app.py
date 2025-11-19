from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from database import db
from routes.auth_routes import auth_bp
from routes.password_routes import passwords_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # CORS para permitir peticiones desde el frontend
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(passwords_bp)

    @app.route("/")
    def index():
        return jsonify({"message": "API del gestor de contraseñas funcionando"})

    return app

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)
