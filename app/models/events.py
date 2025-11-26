from app.database.db import db
from datetime import datetime

class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)

    user_name = db.Column(db.String(100), nullable=False)
    action = db.Column(db.String(100), nullable=False)  
    target = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(100), nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)

    location = db.Column(db.String(100))
    camera_id = db.Column(db.Integer, db.ForeignKey("cameras.id"), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    creator = db.relationship("User", back_populates="events_created")
    camera = db.relationship("Camera", back_populates="events")

    def to_frontend(self):
        return {
            "id": self.id,
            "user": self.user_name,
            "action": self.action,
            "target": self.target,
            "timestamp": self.date.strftime("%Y-%m-%d %H:%M"),
            "type": self.type
        }
