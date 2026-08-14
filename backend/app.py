from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///capstone.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    CORS(app)
    db.init_app(app)

    from models import Ticket

    with app.app_context():
        db.create_all()

    @app.get("/api/health")
    def health():
        return jsonify(status="healthy", service="ticket-api"), 200

    @app.get("/api/tickets")
    def list_tickets():
        tickets = Ticket.query.order_by(Ticket.id.desc()).all()
        return jsonify([t.to_dict() for t in tickets])

    @app.post("/api/tickets")
    def create_ticket():
        data = request.get_json(silent=True) or {}
        title = data.get("title", "").strip()
        description = data.get("description", "").strip()
        priority = data.get("priority", "Medium")

        if not title:
            return jsonify(error="Title is required"), 400

        ticket = Ticket(
            title=title,
            description=description,
            priority=priority
        )
        db.session.add(ticket)
        db.session.commit()
        return jsonify(ticket.to_dict()), 201

    @app.patch("/api/tickets/<int:ticket_id>")
    def update_ticket(ticket_id):
        ticket = db.session.get(Ticket, ticket_id)
        if not ticket:
            return jsonify(error="Ticket not found"), 404

        data = request.get_json(silent=True) or {}
        if "status" in data:
            ticket.status = data["status"]
        if "priority" in data:
            ticket.priority = data["priority"]

        db.session.commit()
        return jsonify(ticket.to_dict())

    @app.delete("/api/tickets/<int:ticket_id>")
    def delete_ticket(ticket_id):
        ticket = db.session.get(Ticket, ticket_id)
        if not ticket:
            return jsonify(error="Ticket not found"), 404

        db.session.delete(ticket)
        db.session.commit()
        return jsonify(message="Ticket deleted")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
