from flask import Blueprint, request, jsonify
from app.controllers.camera_controller import (
    register_camera,
    update_camera,
    delete_camera,
    list_cameras
)
from app.controllers.log_controller import register_log
from app.auth_decorators import token_required, roles_required

cameras_bp = Blueprint('cameras', __name__, url_prefix='/cameras')


# Crear cámara
@cameras_bp.route('/create', methods=['POST'])
@token_required
@roles_required('SuperAdmin')
def create_camera_route(current_user):
    try:
        data = request.get_json()
        response, status = register_camera(data)

        if status == 201:
            register_log(current_user.id, f"Registró una nueva cámara en {data.get('location')}")
        return response, status

    except Exception as e:
        print(f"Error creando cámara: {e}")
        return jsonify({"error": "Error al crear cámara"}), 500


# Actualizar cámara
@cameras_bp.route('/<int:id_camera>', methods=['PUT'])
@token_required
@roles_required('SuperAdmin')
def update_camera_route(current_user, id_camera):
    try:
        data = request.get_json()
        response, status = update_camera(id_camera, data)

        if status == 200:
            register_log(current_user.id, f"Actualizó la cámara con ID {id_camera}")
        return response, status

    except Exception as e:
        print(f"Error actualizando cámara: {e}")
        return jsonify({"error": "Error al actualizar cámara"}), 500


# Eliminar cámara
@cameras_bp.route('/<int:id_camera>', methods=['DELETE'])
@token_required
@roles_required('SuperAdmin')
def delete_camera_route(current_user, id_camera):
    try:
        response, status = delete_camera(id_camera)

        if status == 200:
            register_log(current_user.id, f"Eliminó la cámara con ID {id_camera}")
        return response, status

    except Exception as e:
        print(f"Error eliminando cámara: {e}")
        return jsonify({"error": "Error al eliminar cámara"}), 500


# Listar cámaras
@cameras_bp.route('/list-cameras', methods=['GET'])
@token_required
@roles_required('SuperAdmin', 'Admin', 'Operator')
def list_cameras_route(current_user):
    try:
        return list_cameras()
    except Exception as e:
        print(f"Error listando cámaras: {e}")
        return jsonify({"error": "Error al listar cámaras"}), 500
