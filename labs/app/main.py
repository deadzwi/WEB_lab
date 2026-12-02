import os
import secrets
from pathlib import Path
from flask import send_file
from flask_swagger_ui import get_swaggerui_blueprint
from flask import Flask
from app.db import close_database, migrate
from app.errors import install_errors
from app.routes import products
from app.auth import auth
from app.orders import orders
from app.security import install_security


def create_app(database_path=None):
    app = Flask(__name__)
    app.config["DATABASE"] = database_path or os.environ.get("DATABASE", "catalog.db")
    app.config.update(SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32), SESSION_COOKIE_HTTPONLY=True,
                      SESSION_COOKIE_SAMESITE="Lax", SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE") == "1")
    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/openapi.json")
    def specification():
        return send_file(Path(__file__).with_name("openapi.json"))

    app.register_blueprint(get_swaggerui_blueprint("/docs", "/openapi.json"), url_prefix="/docs")
    app.register_blueprint(auth)
    app.register_blueprint(orders)
    install_security(app)
    app.register_blueprint(products)
    app.teardown_appcontext(close_database)
    install_errors(app)
    with app.app_context():
        migrate()
    return app
