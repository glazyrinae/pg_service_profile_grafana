# app/services/report_service.py
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
import os
from datetime import datetime
from typing import Optional, Dict, Any
from web.data.config import app_config

class ReportService:
    def __init__(self):
        self.reports_dir = app_config.reports_dir
        self._ensure_reports_dir()

    def _ensure_reports_dir(self):
        """Ensure reports directory exists"""
        os.makedirs(self.reports_dir, exist_ok=True)

    async def generate_report(self, session: AsyncSession,  report_name: str, time_interval: int) -> tuple[str, str]:
        """Generate new report and return HTML content"""
        try:
            report = await session.execute(
                text(f"SELECT profile.get_report(:report_name, tstzrange(now() - interval '{time_interval} days', now()))"),
                {"report_name": report_name}
            )
            await session.commit()

            html_report = report.scalar()
            if not html_report:
                raise ValueError("Report generation failed - no report content found")
            
            return html_report,  f"report_{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}"
        except Exception as e:
            raise Exception(f"Failed to generate report '{report_name}': {str(e)}")

    async def get_or_create_report(self, session: AsyncSession, report_name: str, time_interval: int) -> Dict[str, Any]:
        """Get existing report or create new one"""
        html_content,  filename = await self.generate_report(session, report_name, time_interval)
        filename = f"{filename}.html"
        filepath = os.path.join(self.reports_dir, filename)
        
        # Check if report exists on disk
        if not os.path.exists(filepath):
            # Save to disk
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html_content)
        
        # Generate download URL
        download_url = f"http://{app_config.host}:{app_config.port}/reports/{filename}"
        
        return {
            "report_name": report_name,
            "filename": filename,
            "filepath": filepath,
            "download_url": download_url,
            "file_exists": os.path.exists(filepath),
            "file_size": os.path.getsize(filepath) if os.path.exists(filepath) else 0
        }

    def list_reports(self) -> list:
        """List all available reports"""
        reports = []
        for filename in os.listdir(self.reports_dir):
            if filename.endswith('.html'):
                filepath = os.path.join(self.reports_dir, filename)
                stats = os.stat(filepath)
                download_url = f"http://{app_config.host}:{app_config.port}/reports/{filename}"
                reports.append({
                    "filename": filename,
                    "report_name": filename.replace('.html', ''),
                    "download_url": download_url,
                    "size": stats.st_size,
                    "created_at": stats.st_ctime
                })
        return sorted(reports, key=lambda x: x['created_at'], reverse=True)

# Global service instance
report_service = ReportService()