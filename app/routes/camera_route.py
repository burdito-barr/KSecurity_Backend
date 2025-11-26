from flask import Blueprint, request, jsonify
from app.controllers.camera_controller import CameraController

cameras_bp = Blueprint("camera_bp", __name__)
controller = CameraController()

@cameras_bp.route("/cameras/create", methods=["POST"])
def create_camera():
    data = request.json
    new_camera = controller.create(data)
    return jsonify(new_camera), 201

@cameras_bp.route("/cameras/update/<int:id>", methods=["PUT"])
def update_camera(id):
    data = request.json
    updated = controller.update(id, data)
    if not updated:
        return jsonify({"message": "Cámara no encontrada"}), 404
    return jsonify(updated), 200

@cameras_bp.route("/cameras/get-all", methods=["GET"])
def get_cameras():
    return jsonify(controller.get_all()), 200

@cameras_bp.route("/cameras/<int:id>", methods=["GET"])
def get_camera(id):
    camera = controller.get_by_id(id)
    if not camera:
        return jsonify({"message": "Cámara no encontrada"}), 404
    return jsonify(camera), 200

@cameras_bp.route("/cameras/delete/<int:id>", methods=["DELETE"])
def delete_camera(id):
    deleted = controller.delete(id)
    if not deleted:
        return jsonify({"message": "Cámara no encontrada"}), 404
    return jsonify({"message": "Cámara eliminada"}), 200
