from app.models.audi import Audit
from app.database.db import db

def create_log(user_name, action, target, type, created_by, location=None, camera_id=None):

    new_log = Audit(
        user_name=user_name,
        action=action,
        target=target,
        type=type,
        created_by=created_by,
        location=location,
        camera_id=camera_id
    )

    db.session.add(new_log)
    db.session.commit()

    return new_log


def get_all_logs():
    logs = Audit.query.order_by(Audit.timestamp.desc()).all()
    return [log.to_frontend() for log in logs]
