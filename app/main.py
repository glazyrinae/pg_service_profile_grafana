# app/main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager

from web.data.config import app_config
from web.data.db import db_manager
from web.api.endpoints import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting application...")
    yield
    # Shutdown
    print("Shutting down application...")
    await db_manager.disconnect()

app = FastAPI(
    title="PostgreSQL Profile Reports API",
    description="API for generating and managing PostgreSQL performance reports",
    version="1.0.0",
    lifespan=lifespan
)

# Mount static files for reports
app.mount("/reports", StaticFiles(directory=app_config.reports_dir), name="reports")

# Include API routes
app.include_router(router, prefix="/api/v1")

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "PostgreSQL Profile Reports API",
        "version": "1.0.0",
        "endpoints": {
            "get_report": "GET /api/v1/get-report/{report_name}",
            "list_reports": "GET /api/v1/reports",
            "health_check": "GET /api/v1/health"
        },
        "examples": [
            f"http://{app_config.host}:{app_config.port}/api/v1/get-report/daily-report",
            f"http://{app_config.host}:{app_config.port}/api/v1/get-report/weekly-performance"
        ]
    }