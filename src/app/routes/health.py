from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from app.database.connection import get_db
from app.config.settings import settings

router = APIRouter(tags=["Health & Monitoring"])

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

@router.get("/actuator/info")
async def actuator_info():
    """Application information endpoint"""
    return {
        "app": {
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "description": settings.APP_DESCRIPTION
        },
        "build": {
            "timestamp": datetime.utcnow().isoformat()
        }
    }

@router.get("/actuator/metrics")
async def actuator_metrics(db: Session = Depends(get_db)):
    """Application metrics endpoint"""
    total_employees = EmployeeController.get_employee_count(db)
    return {
        "database": {
            "total_employees": total_employees,
            "status": "connected"
        },
        "timestamp": datetime.utcnow().isoformat()
    }