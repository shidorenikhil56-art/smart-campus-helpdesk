from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

tickets = []
ticket_id = 1


@app.route("/")
def home():
    return jsonify({
        "project": "AI Smart Campus Helpdesk",
        "message": "Welcome to Smart Campus Helpdesk",
        "status": "Running"
    })


@app.route("/api/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/tickets", methods=["GET"])
def get_tickets():
    return jsonify(tickets)


@app.route("/api/tickets", methods=["POST"])
def create_ticket():
    global ticket_id

    data = request.get_json(silent=True) or {}

    if not data.get("student_name") or not data.get("issue"):
        return jsonify({"error": "student_name and issue are required"}), 400

    ticket = {
        "id": ticket_id,
        "student_name": data["student_name"],
        "issue": data["issue"],
        "priority": data.get("priority", "Medium"),
        "status": "Open",
        "created_at": datetime.now().isoformat()
    }

    tickets.append(ticket)
    ticket_id += 1

    return jsonify(ticket), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
