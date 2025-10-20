from app.core.database import engine
from sqlalchemy import text
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def test_db_connection():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1")).scalar()
            print("✅ Database connection OK:", result)
    except Exception as e:
        print("❌ Database connection failed:", e)

if __name__ == "__main__":
    test_db_connection()
