# app/api/endpoints.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from typing import Dict, Any

from web.data.db import db_manager
from web.services.report import report_service

router = APIRouter()

async def get_db_session() -> AsyncSession:
    async with db_manager.async_session() as session:
        yield session

@router.get("/get-report/{report_name}")
async def get_report_link(
    report_name: str,
    time_interval: int,
    session: AsyncSession = Depends(get_db_session)
) -> Dict[str, Any]:
    """
    Get download link for a report by name
    If report doesn't exist, create it first
    """
    try:
        result = await report_service.get_or_create_report(session, report_name, time_interval)
        result["message"] = "Report is ready for download"
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing report: {str(e)}")

@router.get("/reports")
async def list_reports() -> Dict[str, Any]:
    """List all available reports"""
    try:
        reports = report_service.list_reports()
        return {
            "reports": reports,
            "count": len(reports)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing reports: {str(e)}")

@router.get("/health")
async def health_check(session: AsyncSession = Depends(get_db_session)) -> Dict[str, Any]:
    """Health check endpoint"""
    try:
        # Test database connection
        result = await session.execute(text("SELECT 1"))
        test_value = result.scalar()
        
        return {
            "status": "healthy",
            "database": "connected" if test_value == 1 else "disconnected",
            "reports_count": len(report_service.list_reports())
        }
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service unhealthy: {str(e)}")