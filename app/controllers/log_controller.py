from datetime import datetime
from app.database.db import db
from app.models.user import User
from app.models.log import Log
from flask import jsonify

# Función para registrar un log
def register_log(user_id, action):

    try:
        log = Log(
            user_id=user_id,
            action=action,
            date=datetime.now()  # Fecha y hora actual
        )
        db.session.add(log)
        db.session.commit()
        return True
    except Exception as e:
        db.session.rollback()
        print(f"Error registrando log: {e}")
        return False

# Obtener todos los logs (solo SuperAdmin puede verlos)
def list_logs(current_user):
    if current_user.rol != "SuperAdmin":
        return jsonify({"error": "No tienes permisos para ver los logs"}), 403

    logs = Log.query.join(User, Log.user_id == User.id).add_columns( # Obtener información del usuario
        User.name, User.rol, Log.action, Log.date
    ).order_by(Log.date.desc()).all()

    data = [
        {
            "user": l.name,
            "role": l.role,
            "action": l.action,
            "date": l.date.strftime("%Y-%m-%d %H:%M:%S")
        }
        for l in logs
    ]
    return jsonify(data), 200


#Ver logs por usuario
def view_logs_users(id_user, current_user):
    if current_user.role != "SuperAdmin":
        return jsonify({"error": "No tienes permisos para ver los logs"}), 403

    logs = Log.query.filter_by(user_id=id_user).order_by(Log.date.desc()).all()
    if not logs:
        return jsonify({"message": "No hay logs para este usuario"}), 404

    data = [
        {
            "action": l.action,
            "date": l.date.strftime("%Y-%m-%d %H:%M:%S")
        }
        for l in logs
    ]
    return jsonify({
        "user_id": id_user,
        "total_logs": len(data),
        "actions": data
    }), 200
