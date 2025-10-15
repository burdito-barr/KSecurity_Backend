from app.database.db import db
from datetime import datetime

class Log(db.Model):
    __tablename__ = 'logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(255), nullable=False)
    date = db.Column(db.DateTime, default=datetime.now) # Fecha y hora del log

    def __init__(self, user_id, action): # Constructor de la clase Log
        self.user_id = user_id
        self.action = action

    def __repr__(self): # Representación del objeto Log 
        return f"<Log user={self.user_id} action={self.action}>" # Sirve para depuración y logging
    
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "action": self.action,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S")
        }