from unittest.mock import AsyncMock, MagicMock

import pytest
import pytest_asyncio
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from src.bootstrap.app import create_app


@pytest.fixture
def app() -> FastAPI:
    """Create FastAPI application instance with injected container."""
    return create_app()


@pytest_asyncio.fixture
async def client(app: FastAPI):
    """Create a high-level asynchronous HTTP client for API testing.

    Initialize an AsyncClient using ASGITransport to communicate directly with
    the FastAPI application instance without making actual network calls.

    Args:
        app: The FastAPI application instance to be tested.

    Yields:
        AsyncClient: An instance of the asynchronous HTTP client.

    """
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def mock_uow(mock_user_repo):
    """Mock the UnitOfWorkProtocol."""
    uow = AsyncMock()
    # When using `async with self.uow:`, it calls __aenter__
    uow.__aenter__.return_value = uow
    uow.users = mock_user_repo
    return uow


@pytest.fixture
def mock_password_hasher():
    """Mock the PasswordHasherProtocol."""
    hasher = MagicMock()
    hasher.hash.return_value = "hashed_password_string"
    return hasher
