from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.auth_decorators import roles_required
from app.controllers.events_controller import (
    register_event,
    update_event,
    list_events_by_date_range,
    get_event_by_id,
    list_events_by_alert_level
)
from app.models.user import User

event_bp = Blueprint("events", __name__, url_prefix="/events")

# Crear un nuevo evento
@event_bp.route("/", methods=["POST"])
@jwt_required()
@roles_required("SuperAdmin", "Admin", "Operator")
def create_event():
    user_id = get_jwt_identity()
    current_user = User.query.get(user_id)  
    if not current_user:
        return jsonify({"error": "Usuario no encontrado"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Datos faltantes"}), 400

    result, status_code = register_event(data, current_user)
    return jsonify(result), status_code

# 
@event_bp.route("/<int:event_id>", methods=["PUT"])
@jwt_required()
@roles_required("SuperAdmin", "Admin")
def update(event_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Datos faltantes"}), 400

    result, status_code = update_event(event_id, data)
    return jsonify(result), status_code

# Listar eventos por rango de fechas
@event_bp.route("/list", methods=["GET"])
@jwt_required()
@roles_required("SuperAdmin", "Admin", "Operator")
def list_events():
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    if not start_date or not end_date:
        return jsonify({"error": "Debe proporcionar start_date y end_date"}), 400

    events = list_events_by_date_range(start_date, end_date)
    # Si devuelve error
    if isinstance(events, tuple) and "error" in events[0]:
        return jsonify(events[0]), events[1]

    return jsonify({"eventos": events}), 200

# Obtener detalle de un evento
# -------------------------------
@event_bp.route("/<int:event_id>", methods=["GET"])
@jwt_required()
@roles_required("SuperAdmin", "Admin", "Operator")
def get_event(event_id):
    event = get_event_by_id(event_id)
    if isinstance(event, tuple) and "error" in event[0]:
        return jsonify(event[0]), event[1]

    return jsonify({"evento": event}), 200

# Listar eventos por nivel de alerta
# -------------------------------
@event_bp.route("/alert-level/<int:level>", methods=["GET"])
@jwt_required()
@roles_required("SuperAdmin", "Admin", "Operator")
def list_events_by_alert(level):
    events = list_events_by_alert_level(level)
    # Si devuelve error
    if isinstance(events, tuple) and "error" in events[0]:
        return jsonify(events[0]), events[1]

    return jsonify({"eventos": events}), 200
