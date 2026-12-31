import os
import sqlite3
from flask import Flask, jsonify, request, render_template
from datetime import datetime
from app.chatbot import get_chatbot_response

app = Flask(__name__)

DATABASE_PATH = os.environ.get(
    "DATABASE_PATH",
    os.path.join(os.path.dirname(__file__), "database", "tickets.db")
)


def get_db_connection():
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                issue TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                status TEXT NOT NULL DEFAULT 'Open',
                created_at TEXT NOT NULL
            )
        """)


init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/tickets", methods=["GET"])
def get_tickets():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM tickets ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


@app.route("/api/tickets", methods=["POST"])
def create_ticket():
    data = request.get_json(silent=True) or {}

    if not data.get("student_name") or not data.get("issue"):
        return jsonify({
            "error": "student_name and issue are required"
        }), 400

    ticket = {
        "student_name": data["student_name"],
        "issue": data["issue"],
        "priority": data.get("priority", "Medium"),
        "status": "Open",
        "created_at": datetime.now().isoformat()
    }

    with get_db_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO tickets
            (student_name, issue, priority, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            ticket["student_name"],
            ticket["issue"],
            ticket["priority"],
            ticket["status"],
            ticket["created_at"]
        ))
        ticket["id"] = cursor.lastrowid

    return jsonify(ticket), 201


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is required"}), 400

    response = get_chatbot_response(message)

    return jsonify({
        "message": message,
        "response": response
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

