
import logging
import os

from dotenv import load_dotenv
from flask import Flask, request, jsonify

load_dotenv()

from db import get_pool  # noqa: E402

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

app = Flask(__name__)


@app.get("/")
def index():
    return "Welcome to the Python App!"


@app.get("/healthz")
def healthz():
    return "OK", 200


@app.get("/db-check")
def db_check():
    try:
        with get_pool().connection(timeout=5) as conn:
            now = conn.execute("SELECT NOW()").fetchone()[0]
        return f"DB connection successful: {now}", 200
    except Exception as error:
        log.error("DB connection failed: %s", error)
        return "Database connection failed", 500


@app.post("/messages")
def create_message():
    data = request.get_json(silent=True) or {}
    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Message is required"}), 400

    try:
        with get_pool().connection(timeout=5) as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS messages ("
                "id SERIAL PRIMARY KEY, "
                "message TEXT NOT NULL, "
                "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
                ")"
            )
            row = conn.execute(
                "INSERT INTO messages (message) VALUES (%s) "
                "RETURNING id, message, created_at",
                (message.strip(),)
            ).fetchone()

        return jsonify({
            "id": row[0],
            "message": row[1],
            "created_at": row[2].isoformat()
        }), 201

    except Exception as error:
        log.error("Failed to save message: %s", error)
        return jsonify({"error": "Could not save message"}), 500


@app.get("/messages")
def get_messages():
    try:
        with get_pool().connection(timeout=5) as conn:
            rows = conn.execute(
                "SELECT id, message, created_at FROM messages ORDER BY id"
            ).fetchall()

        return jsonify([
            {
                "id": row[0],
                "message": row[1],
                "created_at": row[2].isoformat()
            }
            for row in rows
        ]), 200

    except Exception as error:
        log.error("Failed to retrieve messages: %s", error)
        return jsonify({"error": "Could not retrieve messages"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    log.info("App is running on port %s", port)
    app.run(host="0.0.0.0", port=port)
