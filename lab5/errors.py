from flask import jsonify
from werkzeug.exceptions import HTTPException


def install_errors(app):
    @app.errorhandler(HTTPException)
    def http_error(error):
        app.logger.warning("HTTP %s: %s", error.code, error.description)
        response = error.get_response()
        response.set_data(app.json.dumps({"error": error.name, "message": error.description}))
        response.content_type = "application/json"
        return response

    @app.errorhandler(500)
    def server_error(error):
        return jsonify(error="Internal Server Error", message="Ошибка сервера"), 500
