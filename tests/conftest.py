import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database.base import Base
TEST_DB = "sqlite+aiosqlite:///./test.db"
@pytest.fixture(scope="session")
def anyio_backend(): return "asyncio"
@pytest.fixture(scope="session", autouse=True)
async def setup_db():
    e = create_async_engine(TEST_DB, echo=True)
    async with e.begin() as c: await c.run_sync(Base.metadata.create_all)
    yield
    async with e.begin() as c: await c.run_sync(Base.metadata.drop_all)
@pytest.fixture(scope="function")
async def db_session():
    e = create_async_engine(TEST_DB); sl = sessionmaker(e, class_=AsyncSession, expire_on_commit=False)
    async with sl() as s: yield s
@pytest.fixture(scope="function")
async def client(db_session):
    async with AsyncClient(app=app, base_url="http://test") as ac: yield ac
