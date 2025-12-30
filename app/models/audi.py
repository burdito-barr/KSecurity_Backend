from app.database.db import db
from datetime import datetime

class Audit(db.Model):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    target = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(100), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.now)
    location = db.Column(db.String(200), nullable=True)
    camera_id = db.Column(db.Integer, nullable=True)

    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    def to_frontend(self):
        return {
            "id": self.id,
            "user": self.user_name,
            "action": self.action,
            "target": self.target,
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M"),
            "type": self.type
        }
