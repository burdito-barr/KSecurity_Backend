from app.database.db import db
from app.models.user import User
from app.controllers.log_controller import register_log
from app.controllers.audi_controller import create_log
from flask import jsonify
from werkzeug.security import generate_password_hash
from flask_jwt_extended import create_access_token
from datetime import timedelta

# Registro de usuario
def register_user(name, email, password, role, current_user):
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "El correo ya está registrado"}), 400

    user = User(name=name, email=email, password=password, role=role)
    db.session.add(user)
    db.session.commit()

    # Auditoría
    create_log(
        user_name=current_user.name,
        action="agregó",
        target=f"usuario {name} ({email})",
        type="user-add",
        created_by=current_user.id
    )

    return jsonify({"message": f"Usuario {name} registrado correctamente"}), 201


# Login
def login(email, password):
    user = User.query.filter_by(email=email).first()

    if not user or not user.verify_password(password):
        return jsonify({"error": "Email o contraseña incorrectos"}), 401

    if not user.active:
        return jsonify({"error": "Usuario inactivo"}), 403

    access_token = create_access_token(identity=str(user.id))

    # Auditoría
    create_log(
        user_name=user.name,
        action="inició sesión",
        target=f"usuario {user.email}",
        type="access-granted",
        created_by=user.id
    )

    return jsonify({
        "token": access_token,
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role
        }
    }), 200


# Actualizar usuario
def update_user(id_usuario, data, current_user):
    user = User.query.get(id_usuario)
    if not user:
        return jsonify({"error": "Usuario no encontrado"}), 404

    for key, value in data.items():
        if key == "password":
            user.password_hash = generate_password_hash(value)
        elif hasattr(user, key):
            setattr(user, key, value)

    db.session.commit()

    # Auditoría
    create_log(
        user_name=current_user.name,
        action="actualizó",
        target=f"usuario {user.name}",
        type="user-update",
        created_by=current_user.id
    )

    return jsonify({"message": f"Usuario {user.name} actualizado correctamente"}), 200


# Cambiar estado
def change_user_status(id_usuario, activo, current_user):
    user = User.query.get(id_usuario)
    if not user:
        return jsonify({"error": "Usuario no encontrado"}), 404

    user.active = activo
    db.session.commit()

    action = "activó" if activo else "desactivó"

    # Auditoría
    create_log(
        user_name=current_user.name,
        action=action,
        target=f"usuario {user.name}",
        type="user-status",
        created_by=current_user.id
    )

    return jsonify({"message": f"Usuario {user.name} {action} correctamente"}), 200


# Eliminar usuario
def delete_user(id_usuario, current_user):
    user = User.query.get(id_usuario)
    if not user:
        return jsonify({"error": "Usuario no encontrado"}), 404

    db.session.delete(user)
    db.session.commit()

    # Auditoría
    create_log(
        user_name=current_user.name,
        action="eliminó",
        target=f"usuario {user.name}",
        type="user-delete",
        created_by=current_user.id
    )

    return jsonify({"message": f"Usuario {user.name} eliminado correctamente"}), 200


# Listar usuarios
def list_users(current_user):
    users = User.query.all()
    data = [
        {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "role": u.role,
            "active": u.active
        } for u in users
    ]
    return jsonify(data), 200
