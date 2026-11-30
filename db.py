from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

db=SQLAlchemy()

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True,nullable=False)
    password_hash=db.Column(db.String(255),nullable=False)

class Message(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    sender_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    recipient_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    ciphertext=db.Column(db.Text,nullable=False)
    created_at=db.Column(db.DateTime,default=lambda:datetime.now(timezone.utc),nullable=False)
    sender=db.relationship("User",foreign_keys=[sender_id])
    recipient=db.relationship("User",foreign_keys=[recipient_id])
