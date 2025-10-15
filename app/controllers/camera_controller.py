from app.models.camera import Camera
from app.database.db import db
from flask import jsonify
 
def register_camera(data): # Registrar una nueva cámara
    new_camera = Camera(
        location=data.get('location'),
        ip_address=data.get('ip_address'),
        colony=data.get('colony'),
        state=data.get('state')
    )
    db.session.add(new_camera)
    db.session.commit()
    return jsonify({'message': 'Cámara registrada correctamente'}), 201


def update_camera(id_camera, data): # Actualizar datos de una cámara
    camera = Camera.query.get(id_camera)
    if not camera:
        return jsonify({'message': 'Cámara no encontrada'}), 404

    camera.location = data.get('location', camera.location)
    camera.ip_address = data.get('ip_address', camera.ip_address)
    camera.colony = data.get('colony', camera.colony)
    camera.state = data.get('state', camera.state)

    db.session.commit()
    return jsonify({'message': 'Cámara actualizada correctamente'}), 200


def delete_camera(id_camera): # Eliminar una cámara
    camera = Camera.query.get(id_camera)
    if not camera:
        return jsonify({'message': 'Cámara no encontrada'}), 404

    db.session.delete(camera)
    db.session.commit()
    return jsonify({'message': 'Cámara eliminada correctamente'}), 200


def list_cameras(): # Listar todas las cámaras
    cameras = Camera.query.all()
    resultado = [
        {
            'id': c.id,
            'location': c.location,
            'ip_address': c.ip_address,
            'colony': c.colony,
            'state': c.state,
            'created_at': c.created_at.isoformat()
        } for c in cameras
    ]
    return jsonify(resultado), 200

""" def get_camera(id_camera): # Obtener detalles de una cámara específica
    camera = Camera.query.get(id_camera)
    if not camera:
        return jsonify({'message': 'Cámara no encontrada'}), 404

    resultado = {
        'id': camera.id,
        'location': camera.location,
        'ip_address': camera.ip_address,
        'colony': camera.colony,
        'state': camera.state,
        'created_at': camera.created_at.isoformat()
    }
    return jsonify(resultado), 200
 """