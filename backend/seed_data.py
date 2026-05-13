import random
from datetime import datetime, timedelta
from app import app, db
from models import User, Event

def seed_data():
    with app.app_context():
        # Clear existing
        db.drop_all()
        db.create_all()
        
        print("Seeding database...")
        
        event_types = ['registration', 'kyc', 'ipo_screener', 'watchlist', 'trade']
        now = datetime.utcnow()
        
        users = []
        for i in range(100):
            cohort_date = now - timedelta(days=random.randint(0, 30))
            user = User(
                external_id=f"user_{i}",
                cohort_date=cohort_date.date(),
                created_at=cohort_date
            )
            users.append(user)
            db.session.add(user)
        
        db.session.commit()
        
        # Generate events with drop-off logic
        for user in users:
            # Registration always happens
            db.session.add(Event(user_id=user.id, event_type='registration', timestamp=user.created_at))
            
            # KYC (80% conversion)
            if random.random() < 0.8:
                db.session.add(Event(user_id=user.id, event_type='kyc', timestamp=user.created_at + timedelta(hours=1)))
                
                # IPO Screener (60% conversion)
                if random.random() < 0.6:
                    db.session.add(Event(user_id=user.id, event_type='ipo_screener', timestamp=user.created_at + timedelta(hours=2)))
                    
                    # Watchlist (40% conversion)
                    if random.random() < 0.4:
                        db.session.add(Event(user_id=user.id, event_type='watchlist', timestamp=user.created_at + timedelta(hours=3)))
                        
                        # Trade (20% conversion)
                        if random.random() < 0.2:
                            db.session.add(Event(user_id=user.id, event_type='trade', timestamp=user.created_at + timedelta(hours=4)))
        
        # Add some random activity for DAU/WAU
        for _ in range(500):
            user = random.choice(users)
            event = random.choice(event_types)
            ts = now - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
            db.session.add(Event(user_id=user.id, event_type=event, timestamp=ts))
            
        db.session.commit()
        print("Seeding complete.")

if __name__ == '__main__':
    seed_data()
