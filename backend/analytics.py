import pandas as pd
from sqlalchemy import text
from datetime import datetime, timedelta

class AnalyticsEngine:
    def __init__(self, db_engine):
        self.engine = db_engine

    def get_cohort_retention(self):
        """
        Calculates cohort retention using SQL and Pandas.
        Reusable module for cohort segmentation.
        """
        # SQLite compatible date difference
        query = text("""
            SELECT 
                u.cohort_date as cohort,
                CAST(julianday(e.timestamp) - julianday(u.cohort_date) AS INTEGER) as day_diff,
                COUNT(DISTINCT u.id) as user_count
            FROM users u
            JOIN events e ON u.id = e.user_id
            GROUP BY 1, 2
        """)

        
        with self.engine.connect() as conn:
            df = pd.read_sql(query, conn)
            
        # Pivot for heatmap style
        retention = df.pivot(index='cohort', columns='day_diff', values='user_count')
        return retention.to_dict()

    def get_funnel_data(self):
        """
        Drop-off funnel analysis: Registration → KYC → IPO Screener → Watchlist → Trade
        """
        steps = ['registration', 'kyc', 'ipo_screener', 'watchlist', 'trade']
        # Hardcode the steps safely to avoid parameter binding issues with SQLite IN clause
        steps_str = "', '".join(steps)
        query = text(f"""
            SELECT event_type, COUNT(DISTINCT user_id) as unique_users
            FROM events
            WHERE event_type IN ('{steps_str}')
            GROUP BY event_type
        """)
        
        with self.engine.connect() as conn:
            df = pd.read_sql(query, conn)
            
        # Ensure order and calculate drop-off
        df = df.set_index('event_type').reindex(steps).fillna(0).reset_index()
        
        results = []
        prev_count = None
        for _, row in df.iterrows():
            count = int(row['unique_users'])
            drop_off = 0
            if prev_count is not None and prev_count > 0:
                drop_off = ((prev_count - count) / prev_count) * 100
            
            results.append({
                "step": row['event_type'],
                "count": count,
                "drop_off": round(drop_off, 2)
            })
            prev_count = count
            
        return results

    def calculate_active_users(self):
        """Calculates DAU/WAU/MAU for the last 30 days"""
        # This would typically be a more complex query or pre-aggregated
        # For simplicity in this demo, we'll query the events table
        now = datetime.utcnow()
        
        # DAU (Today)
        dau_query = text("SELECT COUNT(DISTINCT user_id) FROM events WHERE timestamp >= :date")
        # WAU (Last 7 days)
        # MAU (Last 30 days)
        
        with self.engine.connect() as conn:
            dau = conn.execute(dau_query, {"date": now - timedelta(days=1)}).scalar()
            wau = conn.execute(dau_query, {"date": now - timedelta(days=7)}).scalar()
            mau = conn.execute(dau_query, {"date": now - timedelta(days=30)}).scalar()
            
        return {"dau": dau, "wau": wau, "mau": mau}
