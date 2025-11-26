from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.controllers.events_controller import (
    register_event,
    update_event,
    get_event_by_id,
    list_events,
    list_events_by_date_range,
    list_events_by_type
)

event_bp = Blueprint("events", __name__, url_prefix="/events")


@event_bp.route("/create", methods=["POST"])
@jwt_required()
def create_event():
    current_user = get_jwt_identity()
    data = request.get_json()
    return register_event(data, current_user)


@event_bp.route("/<int:event_id>", methods=["PUT"])
@jwt_required()
def modify_event(event_id):
    data = request.get_json()
    return update_event(event_id, data)


@event_bp.route("/<int:event_id>", methods=["GET"])
@jwt_required()
def get_event(event_id):
    return get_event_by_id(event_id)


@event_bp.route("/list", methods=["GET"])
@jwt_required()
def get_all_events():
    return list_events()


@event_bp.route("/date-range", methods=["GET"])
@jwt_required()
def list_by_date():
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    if not start_date or not end_date:
        return {"error": "Debes mandar start_date y end_date"}, 400

    return list_events_by_date_range(start_date, end_date)


@event_bp.route("/type/<string:event_type>", methods=["GET"])
@jwt_required()
def list_by_type(event_type):
    return list_events_by_type(event_type)
