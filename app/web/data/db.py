# app/core/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from .config import db_config

class DatabaseManager:
    def __init__(self):
        self.engine = create_async_engine(
            db_config.url,
            echo=True,
            pool_pre_ping=True,
            pool_recycle=300
        )
        self.async_session = sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

    async def get_session(self) -> AsyncSession:
        async with self.async_session() as session:
            try:
                yield session
            finally:
                await session.close()

    async def disconnect(self):
        await self.engine.dispose()

# Global database instance
db_manager = DatabaseManager()