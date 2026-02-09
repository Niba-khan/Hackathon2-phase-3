from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.core.config import settings
import logging
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

logger = logging.getLogger(__name__)

# Function to clean the database URL of problematic parameters
def get_clean_db_url():
    # Check if it's a SQLite URL (which doesn't need cleaning)
    if settings.DATABASE_URL.startswith('sqlite'):
        return settings.DATABASE_URL

    # Parse the original URL
    parsed = urlparse(settings.DATABASE_URL)
    # Parse the query parameters
    query_params = parse_qs(parsed.query)
    # Remove sslmode if it exists, as it causes issues with asyncpg
    if 'sslmode' in query_params:
        del query_params['sslmode']
    if 'channel_binding' in query_params:
        del query_params['channel_binding']
    # Reconstruct the query string
    new_query = urlencode(query_params, doseq=True)
    # Reconstruct the URL without problematic parameters
    clean_url = urlunparse((
        parsed.scheme,
        parsed.netloc,
        parsed.path,
        parsed.params,
        new_query,
        parsed.fragment
    ))
    return clean_url

# Create async engine with cleaned URL
clean_db_url = get_clean_db_url()

# For async operations
if clean_db_url.startswith('sqlite+aiosqlite'):
    # SQLite doesn't support connection pooling
    engine = create_async_engine(
        clean_db_url,
        echo=False,  # Set to True for SQL query logging during development
    )
else:
    # PostgreSQL supports connection pooling
    engine = create_async_engine(
        clean_db_url,
        echo=False,  # Set to True for SQL query logging during development
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        pool_recycle=300,  # Recycle connections every 5 minutes to handle serverless timeouts
        pool_timeout=20,
        pool_reset_on_return="commit",
    )

# Create a synchronous engine for startup/shutdown events
sync_db_url = clean_db_url.replace('+aiosqlite', '') if clean_db_url.startswith('sqlite+aiosqlite') else clean_db_url
sync_engine = create_engine(sync_db_url, echo=False)

# Create async session maker
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Dependency to get async session
async def get_async_session():
    async with AsyncSessionLocal() as session:
        yield session

# Explicitly export the required objects
__all__ = ["engine", "sync_engine", "AsyncSessionLocal", "get_async_session"]