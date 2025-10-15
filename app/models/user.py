from app.database.db import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False)  # SuperAdmin, Admin, Operator
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    #  Relación inversa hacia Event
    events_created = db.relationship("Event", back_populates="creator", lazy=True)

    def __init__(self, name, email, password, role): # Constructor personalizado
        self.name = name
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.role = role

    def verify_password(self, password): # Verificar contraseña
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.name} ({self.role})>'
