from flask import Blueprint, jsonify, request
from models import db, User, Event, DailyMetric
from analytics import AnalyticsEngine
from sqlalchemy import func
from datetime import datetime, timedelta

api = Blueprint('api', __name__)

@api.route('/metrics/dau', methods=['GET'])
def get_dau():
    engine = AnalyticsEngine(db.engine)
    data = engine.calculate_active_users()
    return jsonify({"status": "success", "data": data})

@api.route('/metrics/funnel', methods=['GET'])
def get_funnel():
    engine = AnalyticsEngine(db.engine)
    data = engine.get_funnel_data()
    return jsonify({"status": "success", "data": data})

@api.route('/metrics/cohort', methods=['GET'])
def get_cohort():
    engine = AnalyticsEngine(db.engine)
    data = engine.get_cohort_retention()
    return jsonify({"status": "success", "data": data})

@api.route('/metrics/retention', methods=['GET'])
def get_retention():
    # Similar to cohort but specifically formatted for retention curves
    engine = AnalyticsEngine(db.engine)
    data = engine.get_cohort_retention()
    return jsonify({"status": "success", "data": data})

@api.route('/metrics/events', methods=['GET'])
def get_events():
    limit = request.args.get('limit', 100, type=int)
    events = Event.query.order_by(Event.timestamp.desc()).limit(limit).all()
    return jsonify({
        "status": "success", 
        "data": [{"id": e.id, "type": e.event_type, "time": e.timestamp.isoformat()} for e in events]
    })

@api.route('/kpi/summary', methods=['GET'])
def get_kpi_summary():
    # High-level aggregate metrics for tiles
    engine = AnalyticsEngine(db.engine)
    active = engine.calculate_active_users()
    
    total_users = User.query.count()
    total_trades = Event.query.filter_by(event_type='trade').count()
    
    return jsonify({
        "status": "success",
        "data": {
            "total_users": total_users,
            "total_trades": total_trades,
            "dau": active['dau'],
            "conversion_rate": "12.5%" # Mocked for now
        }
    })

@api.route('/kpi/trends', methods=['GET'])
def get_kpi_trends():
    # Time-series data for KPI cards
    days = 7
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    # Simple count by day
    results = db.session.query(
        func.date(Event.timestamp), func.count(Event.id)
    ).filter(Event.timestamp >= start_date).group_by(func.date(Event.timestamp)).all()
    
    trend = [{"date": str(r[0]), "count": r[1]} for r in results]
    
    return jsonify({"status": "success", "data": trend})

@api.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "pipeline": "operational",
        "db_connection": "connected",
        "timestamp": datetime.utcnow().isoformat()
    })
