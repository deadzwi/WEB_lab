import os
from flask import abort, request
from auth import current_user


def install_security(app):
    allowed = os.environ.get("ALLOWED_ORIGIN", "https://localhost:8443")

    @app.before_request
    def check_request():
        if request.method in {"POST", "PUT", "DELETE"}:
            if request.headers.get("Origin") not in (None, allowed):
                abort(403, "Источник запроса запрещён")
            if request.blueprint == "products":
                current_user()

    @app.after_request
    def cors(response):
        response.vary.add("Origin")
        if request.headers.get("Origin") == allowed:
            response.headers["Access-Control-Allow-Origin"] = allowed
            response.headers["Access-Control-Allow-Credentials"] = "true"
            response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
            response.headers["Access-Control-Allow-Headers"] = "Content-Type, Idempotency-Key"
        return response
