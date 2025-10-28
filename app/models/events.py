from app.database.db import db
from datetime import datetime

class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    camera_id = db.Column(db.Integer, db.ForeignKey("cameras.id"), nullable=False)
    event_type = db.Column(db.String(100), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.now)
    age = db.Column(db.Integer, nullable=True)
    gender = db.Column(db.String(10), nullable=True)
    level = db.Column(db.String(10), nullable=False, default="Media")  # Alta, Media o Baja
    description = db.Column(db.String(255), nullable=True)
    attended = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    cameras = db.relationship("Camera", back_populates="events")
    creator = db.relationship("User", back_populates="events_created")

    def __repr__(self):
        return f"<Event {self.event_type} - Level: {self.level}>"
