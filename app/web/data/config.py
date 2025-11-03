# app/core/config.py
import os
from dataclasses import dataclass

@dataclass
class DatabaseConfig:
    host: str = os.getenv("DB_HOST", "db_profile")
    port: int = int(os.getenv("DB_PORT", "5432"))
    name: str = os.getenv("POSTGRES_DB", "postgres")
    user: str = os.getenv("POSTGRES_USER", "profile")
    password: str = os.getenv("POSTGRES_PASSWORD", "profile")
    
    @property
    def url(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"

@dataclass
class AppConfig:
    reports_dir: str = "./web/reports"
    host: str = os.getenv("APP_HOST", "localhost")
    port: int = int(os.getenv("APP_PORT", "8080"))

# Global config instance
db_config = DatabaseConfig()
app_config = AppConfig()