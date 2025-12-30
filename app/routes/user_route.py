from flask import Blueprint, request, jsonify
from app.controllers.user_controller import (
    register_user,
    login,
    update_user,
    change_user_status,
    delete_user,
    list_users
)
from app.auth_decorators import token_required, roles_required
from werkzeug.security import check_password_hash
from app.models.user import User

user_bp = Blueprint("users", __name__, url_prefix="/users")

# Registro de usuarios (solo SuperAdmin)
@user_bp.route("/register", methods=["POST"])
@token_required
@roles_required("SuperAdmin")
def register_route(current_user):
    data = request.get_json()
    return register_user(
        data.get("name"),
        data.get("email"),
        data.get("password"),
        data.get("role"),
        current_user
    )
# Login de usuario
@user_bp.route("/login", methods=["POST"])
def login_route():
    data = request.get_json()
    return login(data.get("email"), data.get("password"))


@user_bp.route("/validar-usuario", methods=["POST"])
def validar_usuario():
    data = request.get_json()
    user_id = data.get("id")
    password = data.get("password")

    print("🔥 LLEGÓ PETICIÓN:")
    print("ID recibido:", user_id)
    print("Password recibido:", password)

    user = User.query.filter_by(id=int(user_id)).first()


    if not user:
        print("❌ Usuario no encontrado")
        return jsonify({"error": "Usuario no encontrado"}), 404

    print("Usuario encontrado:", user.name)
    print("Rol:", user.role)

    if not user.verify_password(password):
        print("❌ Contraseña incorrecta")
        return jsonify({"error": "Contraseña incorrecta"}), 401

    print("✔ Validación correcta")

    return jsonify({
        "message": "Usuario válido",
        "user": {
            "id": user.id,
            "name": user.name,
            "role": user.role
        }
    }), 200

# Actualizar usuario (solo SuperAdmin)
@user_bp.route("/update/<int:id_usuario>", methods=["PUT"])
@token_required
@roles_required("SuperAdmin")
def update_user_route(current_user, id_usuario):
    data = request.get_json()
    return update_user(id_usuario, data, current_user)

# Cambiar estado (activar/desactivar) (solo SuperAdmin)
@user_bp.route("/status/<int:id_usuario>", methods=["PUT"])
@token_required
@roles_required("SuperAdmin")
def change_status_route(current_user, id_usuario):
    data = request.get_json()
    return change_user_status(id_usuario, data.get("activo"), current_user)

# Eliminar usuario (solo SuperAdmin)

@user_bp.route("/delete/<int:id_usuario>", methods=["DELETE"])
@token_required            
@roles_required("SuperAdmin")
def delete_user_route(current_user, id_usuario):
    return delete_user(id_usuario, current_user)

# Listar usuarios (solo SuperAdmin)
@user_bp.route("/list", methods=["GET"])
@token_required
@roles_required("SuperAdmin")
def list_users_route(current_user):
    return list_users(current_user)

@user_bp.route("/init-superadmin", methods=["POST"])
def init_superadmin():
    from app.models.user import User
    from app.database.db import db

    # Evitar duplicados
    if User.query.filter_by(role="SuperAdmin").first():
        return jsonify({"message": "Ya existe un SuperAdmin"}), 400

    data = request.get_json()
    new_user = User(
        name=data.get("name", "SuperAdmin"),
        email=data.get("email", "superadmin@keysecurity.com"),
        password=data.get("password", "123456"),
        role="SuperAdmin"
    )
    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "SuperAdmin creado correctamente",
        "user": {
            "name": new_user.name,
            "email": new_user.email,
            "role": new_user.role
        }
    }), 201
