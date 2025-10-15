from app.database.db import db
from datetime import datetime

class Report(db.Model):
    __tablename__ = 'reports'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    level = db.Column(db.String(20), nullable=False)  # Alta, Media, Baja
    created_at = db.Column(db.DateTime, default=datetime.now)

    # Relaciones (opcional)
    camera_id = db.Column(db.Integer, db.ForeignKey('cameras.id'), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    # Propiedades reversas
    camera = db.relationship('Camera', backref='reports', lazy=True)
    user = db.relationship('User', backref='reports', lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "level": self.level,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "camera_id": self.camera_id,
            "user_id": self.user_id
        }
