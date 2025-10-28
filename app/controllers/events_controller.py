from app.models.events import Event
from app.database.db import db
from flask import jsonify
from datetime import datetime

# Registrar un nuevo evento
def register_event(data, current_user_id):
    title = data.get("title")
    description = data.get("description")
    event_type = data.get("event_type")
    status = data.get("status", "Pendiente")
    camera_id = data.get("camera_id")

    if not all([title, description, event_type]):
        return {"error": "Faltan campos obligatorios"}, 400

    new_event = Event(
        title=title,
        description=description,
        event_type=event_type,
        status=status,
        camera_id=camera_id,
        user_id=current_user_id
    )
    db.session.add(new_event)
    db.session.commit()

    return {
        "message": "Evento registrado correctamente",
        "event": new_event.to_dict()
    }, 201


# Actualizar evento
def update_event(event_id, data):
    event = Event.query.get(event_id)
    if not event:
        return {"error": "Evento no encontrado"}, 404

    event.title = data.get("title", event.title)
    event.description = data.get("description", event.description)
    event.event_type = data.get("event_type", event.event_type)
    event.status = data.get("status", event.status)
    event.camera_id = data.get("camera_id", event.camera_id)

    db.session.commit()
    return {
        "message": "Evento actualizado correctamente",
        "event": event.to_dict()
    }, 200


# Listar eventos por rango de fechas
def list_events_by_date_range(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        return {"error": "Formato de fecha inválido (usar YYYY-MM-DD)"}, 400

    events = Event.query.filter(Event.created_at.between(start, end)).all()
    return [e.to_dict() for e in events]


# Obtener detalle de un evento
def get_event_by_id(event_id):
    event = Event.query.get(event_id)
    if not event:
        return {"error": "Evento no encontrado"}, 404
    return event.to_dict()

# Listar eventos por rango de nivel de alerta
def list_events_by_alert_level(level):
    if level < 1 or level > 5:
        return {"error": "Nivel de alerta inválido (debe ser entre 1 y 5)"}, 400

    events = Event.query.filter_by(alert_level=level).all()
    return [e.to_dict() for e in events]