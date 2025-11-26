from app.database.db import db
from datetime import datetime

class Camera(db.Model):
    __tablename__ = 'cameras'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    ip = db.Column(db.String(50), nullable=False, unique=True)
    area = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), default='connected')
    last_seen = db.Column(db.DateTime, default=datetime.now)

  
    events = db.relationship("Event", back_populates="camera", lazy=True)
    reports = db.relationship('Report', back_populates='camera', lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "ip": self.ip,
            "area": self.area,
            "status": self.status,
            "last_seen": self.last_seen.strftime("%Y-%m-%d %H:%M:%S")
        }
