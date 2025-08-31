from core.logging import get_Logger
from core.db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi import Depends
from core.db import SessionLocal
logger=get_Logger()

def welcome_service():
    logger.info("welcome to the test page")
    return "welcome to the test and test page"


def health_check_service():
    try:
        db = SessionLocal()
        result = db.execute(text("SELECT 1")).fetchone()
        db.close()
        if result:
            return {"status": "UP", "db": "Postgres is reachable"}
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        return {"status": "DOWN", "error": str(e)}