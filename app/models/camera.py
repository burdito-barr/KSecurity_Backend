# app/models/camera.py
from app.database.db import db
from datetime import datetime

class Camera(db.Model):
    __tablename__ = 'cameras'

    id = db.Column(db.Integer, primary_key=True)
    location = db.Column(db.String(200), nullable=False)
    ip_address = db.Column(db.String(45), nullable=True)
    colony = db.Column(db.String(120), nullable=True)
    state = db.Column(db.String(120), nullable=True) 
    created_at = db.Column(db.DateTime, default=datetime.now)

    # Relación con eventos (una cámara puede tener varios eventos)
    events = db.relationship('Event', backref='camera', lazy=True)

    def __repr__(self):
        return f'<Camera {self.location}>'
