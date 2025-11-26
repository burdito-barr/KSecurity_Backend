from flask import Blueprint
from app.controllers.log_controller import list_logs, view_logs_users
from app.auth_decorators import token_required, roles_required

log_bp = Blueprint("logs", __name__, url_prefix="/logs")

# Ver todos los logs (solo SuperAdmin)
@log_bp.route("/list-logs", methods=["GET"])
@token_required
@roles_required("SuperAdmin")
def get_logs(current_user):
    return list_logs(current_user)

# Ver logs de un usuario específico
@log_bp.route("/user/<int:id_usuario>", methods=["GET"])
@token_required
@roles_required("SuperAdmin")
def get_user_logs(current_user, id_usuario):
    return view_logs_users(id_usuario, current_user)
