import os
from flask import Flask
from db import close_database, migrate
from errors import install_errors
from routes import products


def create_app(database_path=None):
    app = Flask(__name__)
    app.config["DATABASE"] = database_path or os.environ.get("DATABASE", "catalog.db")
    app.register_blueprint(products)
    app.teardown_appcontext(close_database)
    install_errors(app)
    with app.app_context():
        migrate()
    return app
