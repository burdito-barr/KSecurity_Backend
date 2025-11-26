from app.database.db import db
from datetime import datetime

class Report(db.Model):
    __tablename__ = "reports"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    violence_level = db.Column(db.Integer, nullable=False)
    urgency = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    location = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)

    camera = db.relationship('Camera', back_populates='reports')

    camera_id = db.Column(db.Integer, db.ForeignKey("cameras.id"), nullable=True)

    def to_json(self):
        return {
            "id": self.id,
            "title": self.title,
            "violence_level": self.violence_level,
            "urgency": self.urgency,
            "status": self.status,
            "location": self.location,
            "description": self.description,
            "camera_id": self.camera_id  
    }

