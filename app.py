#!/usr/bin/env python3
"""
Simple RESTful Task Manager (Flask + PostgreSQL)
Author:  Your-Name
"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.exceptions import BadRequest, NotFound

from models import db, Task
from routes import api
from config import CONFIG
from utils import make_response, error_response

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.update(CONFIG)
    db.init_app(app)
    CORS(app)

    # Register blueprints
    app.register_blueprint(api, url_prefix="/api")

    # Health-check
    @app.route("/health")
    def health():
        return make_response({"status": "ok"})

    # Global error handlers
    @app.errorhandler(404)
    def handle_404(err):
        return error_response("Resource not found", 404)

    @app.errorhandler(400)
    def handle_400(err):
        return error_response("Bad request", 400)

    @app.errorhandler(500)
    def handle_500(err):
        return error_response("Internal server error", 500)

    return app


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=CONFIG["DEBUG"])