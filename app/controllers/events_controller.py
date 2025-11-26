from app.models.events import Event
from app.database.db import db
from flask import jsonify
from datetime import datetime
from app.models.user import User


def register_event(data, current_user_id):

    user = User.query.get(current_user_id)

    if not user:
        return jsonify({"error": "Usuario no válido"}), 400

    user_name = user.name
    action = data.get("action")
    target = data.get("target")
    type_event = data.get("type")
    location = data.get("location")
    camera_id = data.get("camera_id")

    if not action or not target or not type_event:
        return jsonify({"error": "Faltan campos obligatorios"}), 400

    new_event = Event(
        user_name=user_name,
        action=action,
        target=target,
        type=type_event,
        location=location,
        camera_id=camera_id,
        created_by=current_user_id,
        date=datetime.now()
    )

    db.session.add(new_event)
    db.session.commit()

    return jsonify({
        "message": "Evento registrado correctamente",
        "event": new_event.to_frontend()   
    }), 201


def create_audit_event(user_id, action, target, type_event, location=None, camera_id=None):
    user = User.query.get(user_id)

    user_name = user.name if user else "Sistema"

    event = Event(
        user_name=user_name,
        action=action,
        target=target,
        type=type_event,
        location=location,
        camera_id=camera_id,
        created_by=user_id if user else None,
        date=datetime.now()
    )

    db.session.add(event)
    db.session.commit()


def update_event(event_id, data):
    event = Event.query.get(event_id)

    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404

    event.action = data.get("action", event.action)
    event.target = data.get("target", event.target)
    event.type = data.get("type", event.type)
    event.location = data.get("location", event.location)
    event.camera_id = data.get("camera_id", event.camera_id)

    db.session.commit()

    return jsonify({
        "message": "Evento actualizado correctamente",
        "event": event.to_frontend()  
    }), 200


def get_event_by_id(event_id):
    event = Event.query.get(event_id)

    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404

    return jsonify(event.to_frontend()), 200


def list_events():
    events = Event.query.order_by(Event.date.desc()).all()
    return jsonify([e.to_frontend() for e in events]), 200


def list_events_by_date_range(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
    except:
        return jsonify({"error": "Formato de fecha inválido, usa YYYY-MM-DD"}), 400

    events = Event.query.filter(Event.date.between(start, end)).all()
    return jsonify([e.to_frontend() for e in events]), 200

def list_events_by_type(event_type):
    eventos = Event.query.filter(Event.type.like(f"{event_type}%")).all()
    return [e.to_frontend() for e in eventos], 200

