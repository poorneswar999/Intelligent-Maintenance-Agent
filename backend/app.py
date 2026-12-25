"""Flask routes. Workflow: validate, classify, validate again, store, return."""
import logging

from flask import Flask, jsonify, request
from flask_cors import CORS
from pydantic import ValidationError
from werkzeug.exceptions import HTTPException

import classifier
import database
from config import Config
from models import ComplaintIn


def error(message, code):
    return jsonify(error=message), code


def with_flag(row):
    return {**row, "requires_inspection":
            classifier.needs_inspection(row["complaint"], row["priority"])}


def create_app():
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
    CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGINS}})

    @app.post("/api/complaints")
    def create_complaint():
        try:
            data = ComplaintIn.model_validate(request.get_json(silent=True))
        except ValidationError:
            return error("Send JSON with a 'complaint' string of 5 to 2000 "
                         "characters that contains words.", 400)
        result = classifier.classify(data.complaint)
        row = database.insert_complaint(data.complaint, result.category,
                                        result.priority, result.explanation)
        return jsonify(with_flag(row)), 201

    @app.get("/api/complaints")
    def list_complaints():
        return jsonify([with_flag(r) for r in database.get_complaints()])

    @app.get("/api/complaints/<int:complaint_id>")
    def one_complaint(complaint_id):
        row = database.get_complaint(complaint_id)
        return jsonify(with_flag(row)) if row else error("Complaint not found.", 404)

    @app.get("/api/health")
    def health():
        try:
            database.ping()
            db_ok = True
        except database.DatabaseError:
            db_ok = False
        return jsonify(status="ok" if db_ok else "degraded", backend="up",
                       database="up" if db_ok else "down",
                       gemini_key_configured=bool(Config.GEMINI_API_KEY)
                       ), 200 if db_ok else 503

    # Log the detail; send the user a safe message.
    def handler(message, code):
        def handle(exc):
            app.logger.error("%s: %s", type(exc).__name__, exc)
            return error(message, code)
        return handle

    app.register_error_handler(classifier.AIServiceError, handler(
        "The AI service is unavailable. Try again shortly.", 503))
    app.register_error_handler(classifier.InvalidAIResponse, handler(
        "The AI returned an invalid result. Nothing was saved; try again.", 502))
    app.register_error_handler(database.DatabaseError, handler(
        "The database is unavailable.", 503))

    @app.errorhandler(Exception)
    def unexpected(exc):
        if isinstance(exc, HTTPException):
            return error(exc.description, exc.code)
        app.logger.exception("Unhandled error")
        return error("Unexpected server error.", 500)

    return app


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        database.init_db()
    except database.DatabaseError as exc:
        logging.error("Database initialisation failed: %s", exc)
    create_app().run(host="127.0.0.1", port=5000)
