import os
from flask import Flask
from db import close_database, migrate
from errors import install_errors
from routes import products
from auth import auth
from orders import orders
from security import install_security


def create_app(database_path=None):
    app = Flask(__name__)
    app.config["DATABASE"] = database_path or os.environ.get("DATABASE", "catalog.db")
    app.config.update(SECRET_KEY=os.environ["SECRET_KEY"], SESSION_COOKIE_HTTPONLY=True,
                      SESSION_COOKIE_SAMESITE="Lax", SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE") == "1")
    app.register_blueprint(auth)
    app.register_blueprint(orders)
    install_security(app)
    app.register_blueprint(products)
    app.teardown_appcontext(close_database)
    install_errors(app)
    with app.app_context():
        migrate()
    return app
