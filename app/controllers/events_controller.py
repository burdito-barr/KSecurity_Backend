from app.models.events import Event
from app.database.db import db
from flask import jsonify
from datetime import datetime

# Registrar un nuevo evento
def register_event(data, current_user_id):
    title = data.get("title")
    description = data.get("description")
    alert_level = data.get("alert_level")
    location = data.get("location")

    if not title or not description or not alert_level:
        return jsonify({"error": "Faltan campos obligatorios"}), 400

    new_event = Event(
        title=title,
        description=description,
        alert_level=alert_level,
        location=location,
        created_by=current_user_id,
        date=datetime.now()
    )

    db.session.add(new_event)
    db.session.commit()

    return jsonify({"message": "Evento registrado exitosamente", "event": new_event.serialize()}), 201


# Actualizar un evento existente
def update_event(event_id, data):
    event = Event.query.get(event_id)
    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404

    event.title = data.get("title", event.title)
    event.description = data.get("description", event.description)
    event.alert_level = data.get("alert_level", event.alert_level)
    event.location = data.get("location", event.location)

    db.session.commit()

    return jsonify({"message": "Evento actualizado correctamente", "event": event.serialize()}), 200


# Listar eventos por rango de fechas
def list_events_by_date_range(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        return jsonify({"error": "Formato de fecha inválido, usa YYYY-MM-DD"}), 400

    events = Event.query.filter(Event.date >= start, Event.date <= end).all()
    return jsonify([e.serialize() for e in events]), 200


# Obtener un evento por ID
def get_event_by_id(event_id):
    event = Event.query.get(event_id)
    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404
    return jsonify(event.serialize()), 200


# Listar eventos por nivel de alerta
def list_events_by_alert_level(alert_level):
    events = Event.query.filter_by(alert_level=alert_level).all()
    return jsonify([e.serialize() for e in events]), 200
