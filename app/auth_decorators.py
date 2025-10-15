from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify
from app.models.user import User
from app.database.db import db     


# Decorador para verificar que el usuario esté autenticado (JWT válido)
def token_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
            identity = get_jwt_identity()
            
            # identity será string → con
            # vertir a int
            user = User.query.get(int(identity))
            if not user or not user.active:
                return jsonify({"error": "Usuario no válido o inactivo"}), 401

        except Exception as e:
            print("Error en token_required:", e)
            return jsonify({"error": "Token inválido o expirado"}), 401

        return fn(user, *args, **kwargs)
    return wrapper


#  Decorador para verificar roles específicos
def roles_required(*roles_permitidos):
    def decorator(fn):
        @wraps(fn)
        def wrapper(current_user, *args, **kwargs):
            if current_user.role not in roles_permitidos:
                return jsonify({
                    "error": f"Acceso denegado. Rol '{current_user.role}' no autorizado."
                }), 403
            return fn(current_user, *args, **kwargs)
        return wrapper
    return decorator
