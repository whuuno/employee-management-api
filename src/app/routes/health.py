from fastapi import APIRouter
from datetime import datetime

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