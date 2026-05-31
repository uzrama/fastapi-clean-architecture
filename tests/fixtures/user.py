import uuid
from unittest.mock import AsyncMock

import pytest

from src.domain.entities.user import UserEntity


@pytest.fixture
def mock_user_repo():
    """Mock the UserRepositoryProtocol."""
    repo = AsyncMock()
    return repo


@pytest.fixture
def sample_user_entity():
    """Provide a standard user entity for testing."""
    return UserEntity(
        id=uuid.uuid4(), email="test@example.com", hashed_password="hashed_password_string", full_name="Test User"
    )


@pytest.fixture
def unique_email() -> str:
    """Generate a unique email to avoid database collisions during tests.

    Returns:
        str: A randomized, valid email address.

    """
    return f"testuser_{uuid.uuid4().hex[:8]}@example.com"


@pytest.fixture
def valid_password() -> str:
    """Provide a standard valid password that passes Pydantic validation.

    Returns:
        str: A valid password string.

    """
    return "SecurePassword123!"
