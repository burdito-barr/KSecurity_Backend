# app/models/events.py
from app.database.db import db
from datetime import datetime

class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.now)
    alert_level = db.Column(db.String(50), nullable=False)  # Ej: "Low", "Medium", "High"
    location = db.Column(db.String(100))

    # Foreign key al usuario creador
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    creator = db.relationship("User", back_populates="events_created")

    # Foreign key a la cámara (opcional)
    camera_id = db.Column(db.Integer, db.ForeignKey("cameras.id"), nullable=True)
    cameras = db.relationship("Camera", back_populates="events")

    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S"),
            "alert_level": self.alert_level,
            "location": self.location,
            "created_by": self.created_by,
            "camera_id": self.camera_id
        }
