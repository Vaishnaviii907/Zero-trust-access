from datetime import datetime
from . import db, bcrypt

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    last_login_ip = db.Column(db.String(64))
    last_login_time = db.Column(db.DateTime)
    trust_score = db.Column(db.Float, default=0.8)

    def set_password(self, password: str):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password: str) -> bool:
        return bcrypt.check_password_hash(self.password_hash, password)

class LoginLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    ip = db.Column(db.String(64))
    device = db.Column(db.String(256))
    ts = db.Column(db.DateTime, default=datetime.utcnow)
    risk = db.Column(db.Float)
    decision = db.Column(db.String(16))  # ALLOW | MFA | BLOCK
