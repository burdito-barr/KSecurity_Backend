from flask import Blueprint, jsonify, request
from app.auth_decorators import token_required
from app.controllers.audi_controller import get_all_logs, create_log

audit_bp = Blueprint("audit", __name__, url_prefix="/audit")

# Obtener todos los logs
@audit_bp.route("/", methods=["GET"])
@token_required
def get_audit_logs(current_user):
    logs = get_all_logs()
    return jsonify({"logs": logs}), 200


# Registrar un log manual (por si lo ocupas)
@audit_bp.route("/create", methods=["POST"])
@token_required
def create_audit(current_user):
    data = request.json

    log = create_log(
        user_name=current_user.name,
        action=data.get("action"),
        target=data.get("target"),
        type=data.get("type"),
        created_by=current_user.id,
        location=data.get("location"),
        camera_id=data.get("camera_id")
    )

    return jsonify({"message": "Log registrado", "log": log.to_frontend()}), 201
