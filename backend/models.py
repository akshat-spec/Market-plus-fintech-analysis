from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    external_id = db.Column(db.String(50), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    cohort_date = db.Column(db.Date, nullable=False)  # For cohort analysis
    
    events = db.relationship('Event', backref='user', lazy=True)

class Event(db.Model):
    __tablename__ = 'events'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    event_type = db.Column(db.String(50), nullable=False)  # registration, kyc, ipo_screener, watchlist, trade
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    metadata_json = db.Column(db.JSON, nullable=True)

class DailyMetric(db.Model):
    """Cached metrics for fast retrieval"""
    __tablename__ = 'daily_metrics'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, unique=True, nullable=False)
    dau = db.Column(db.Integer, default=0)
    wau = db.Column(db.Integer, default=0)
    mau = db.Column(db.Integer, default=0)
    new_users = db.Column(db.Integer, default=0)
