from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.controllers.events_controller import (
    register_event,
    update_event,
    list_events_by_date_range,
    get_event_by_id,
    list_events_by_alert_level
)

event_bp = Blueprint("events", __name__, url_prefix="/events")


# Crear un nuevo evento
@event_bp.route("/create", methods=["POST"])
@jwt_required()
def create_event():
    current_user = get_jwt_identity()
    data = request.get_json()
    return register_event(data, current_user)


# Actualizar un evento
@event_bp.route("/<int:event_id>", methods=["PUT"])
@jwt_required()
def modify_event(event_id):
    data = request.get_json()
    return update_event(event_id, data)


# Obtener un evento por ID
@event_bp.route("/<int:event_id>", methods=["GET"])
@jwt_required()
def get_event(event_id):
    return get_event_by_id(event_id)


# Listar eventos por rango de fechas
@event_bp.route("/date-range", methods=["GET"])
@jwt_required()
def list_by_date():
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")
    return list_events_by_date_range(start_date, end_date)


# Listar eventos por nivel de alerta
@event_bp.route("/alert-level/<string:level>", methods=["GET"])
@jwt_required()
def list_by_alert(level):
    return list_events_by_alert_level(level)
