from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from app.config import settings

# The engine manages the pool of connections to PostgreSQL.
# Created once and shared for the whole app's lifetime.
engine = create_async_engine(settings.DATABASE_URL, echo=True)

# A factory that produces new AsyncSession objects on demand.
# expire_on_commit=False keeps loaded objects usable after a commit.
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    """Base class all ORM models will inherit from (used in a later session)."""


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields a database session per request,
    and guarantees it is closed afterwards."""
    async with AsyncSessionLocal() as session:
        yield session
