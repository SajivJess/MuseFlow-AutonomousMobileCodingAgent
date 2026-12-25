import asyncio
import os
import shutil
import tempfile
from typing import Generator

import pytest

_TEST_DB_DIR = tempfile.mkdtemp(prefix="museflow_pytest_db_")
_TEMP_DB_PATH = os.path.join(_TEST_DB_DIR, "test_suite.db").replace(os.sep, "/")
if "DATABASE_URL" not in os.environ:
    os.environ["DATABASE_URL"] = f"sqlite+aiosqlite:///{_TEMP_DB_PATH}"

from fastapi.testclient import TestClient  # noqa: E402
from app.core.config import settings  # noqa: E402
from app.db.base import Base  # noqa: E402
import app.db.models  # noqa: E402, F401
from app.db.session import engine  # noqa: E402
from app.main import app  # noqa: E402


async def _ensure_test_schema() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()


@pytest.fixture(scope="session", autouse=True)
def initialize_test_database() -> Generator[None, None, None]:
    """Ensure SQLite tables exist before tests run without dirtying the repo tree."""
    asyncio.run(_ensure_test_schema())
    try:
        yield
    finally:
        asyncio.run(engine.dispose())
        shutil.rmtree(_TEST_DB_DIR, ignore_errors=True)


@pytest.fixture(autouse=True)
def default_simulated_for_tests(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "AGENT_PROVIDER", "simulated")


@pytest.fixture(scope="module")
def client() -> Generator[TestClient, None, None]:
    """Test client fixture for synchronous testing."""
    with TestClient(app) as test_client:
        yield test_client
