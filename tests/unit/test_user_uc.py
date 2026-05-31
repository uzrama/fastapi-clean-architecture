import uuid
from unittest.mock import AsyncMock, MagicMock

import pytest

from src.application.common.dto.pagination import PaginationQuery
from src.application.users.dto.user import SignUpRequest, UserUpdateRequest
from src.application.users.use_cases.create_user import CreateUserUseCase
from src.application.users.use_cases.delete_user import DeleteUserUseCase
from src.application.users.use_cases.get_user import GetUserUseCase
from src.application.users.use_cases.get_users import GetUsersUseCase
from src.application.users.use_cases.update_user import UpdateUserUseCase
from src.domain.entities.user import UserEntity
from src.domain.exceptions.users import UserAlreadyExistsError, UserNotFoundError


# --- CreateUserUseCase Tests ---
@pytest.mark.asyncio
async def test_create_user_success(
    mock_uow: AsyncMock, mock_password_hasher: MagicMock, sample_user_entity: UserEntity
) -> None:
    """Verify that a new user is successfully created.

    Simulate a scenario where the requested email does not exist. Ensure that
    the password is hashed, the user is added to the repository, and the
    transaction is committed.

    Args:
        mock_uow: The mocked Unit of Work.
        mock_password_hasher: The mocked password hasher.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_by_email.return_value = None
    mock_uow.users.add.return_value = sample_user_entity
    use_case = CreateUserUseCase(mock_uow, mock_password_hasher)
    request = SignUpRequest(email="test@example.com", password="SecurePassword123!", full_name="Test User")

    response = await use_case.execute(request)

    assert response.email == "test@example.com"
    assert response.full_name == "Test User"
    mock_password_hasher.hash.assert_called_once_with("SecurePassword123!")
    mock_uow.users.add.assert_called_once()
    mock_uow.commit.assert_called_once()


@pytest.mark.asyncio
async def test_create_user_already_exists(
    mock_uow: AsyncMock, mock_password_hasher: MagicMock, sample_user_entity: UserEntity
) -> None:
    """Verify that creating a user with an existing email raises an exception.

    Simulate a scenario where the requested email is already registered. Ensure
    that `UserAlreadyExistsError` is raised and no database modifications occur.

    Args:
        mock_uow: The mocked Unit of Work.
        mock_password_hasher: The mocked password hasher.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_by_email.return_value = sample_user_entity
    use_case = CreateUserUseCase(mock_uow, mock_password_hasher)
    request = SignUpRequest(email="test@example.com", password="SecurePassword123!", full_name="Test User")

    with pytest.raises(UserAlreadyExistsError):
        await use_case.execute(request)

    mock_uow.users.add.assert_not_called()
    mock_uow.commit.assert_not_called()


# --- GetUserUseCase Tests ---
@pytest.mark.asyncio
async def test_get_user_success(mock_uow: AsyncMock, sample_user_entity: UserEntity) -> None:
    """Verify that a specific user can be successfully retrieved by their ID.

    Args:
        mock_uow: The mocked Unit of Work.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_by_id.return_value = sample_user_entity
    use_case = GetUserUseCase(mock_uow)

    response = await use_case.execute(sample_user_entity.id)

    assert response.id == sample_user_entity.id
    mock_uow.users.get_by_id.assert_called_once_with(sample_user_entity.id)


@pytest.mark.asyncio
async def test_get_user_not_found(mock_uow: AsyncMock) -> None:
    """Verify that retrieving a non-existent user raises an exception.

    Args:
        mock_uow: The mocked Unit of Work.

    """
    mock_uow.users.get_by_id.return_value = None
    use_case = GetUserUseCase(mock_uow)
    random_id = uuid.uuid4()

    with pytest.raises(UserNotFoundError):
        await use_case.execute(random_id)


# --- GetUsersUseCase Tests ---
@pytest.mark.asyncio
async def test_get_users_success(mock_uow: AsyncMock, sample_user_entity: UserEntity) -> None:
    """Verify that a paginated list of users is successfully retrieved.

    Args:
        mock_uow: The mocked Unit of Work.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_all.return_value = ([sample_user_entity], 1)
    use_case = GetUsersUseCase(mock_uow)
    query = PaginationQuery(limit=10, offset=0)

    response = await use_case.execute(query)

    assert response.total == 1
    assert len(response.items) == 1
    mock_uow.users.get_all.assert_called_once_with(10, 0)


# --- UpdateUserUseCase Tests ---
@pytest.mark.asyncio
async def test_update_user_success(
    mock_uow: AsyncMock, mock_password_hasher: MagicMock, sample_user_entity: UserEntity
) -> None:
    """Verify that an existing user's details are successfully updated.

    Ensure that when valid updates (including a new password) are provided,
    they are applied, the password is re-hashed, and changes are committed.

    Args:
        mock_uow: The mocked Unit of Work.
        mock_password_hasher: The mocked password hasher.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_by_id.return_value = sample_user_entity
    mock_uow.users.update.return_value = sample_user_entity
    use_case = UpdateUserUseCase(mock_uow, mock_password_hasher)
    request = UserUpdateRequest(full_name="Updated Name", password="NewPassword123!")

    response = await use_case.execute(sample_user_entity.id, request)

    assert response.id == sample_user_entity.id
    mock_password_hasher.hash.assert_called_once_with("NewPassword123!")
    mock_uow.users.update.assert_called_once_with(sample_user_entity)
    mock_uow.commit.assert_called_once()


@pytest.mark.asyncio
async def test_update_user_not_found(mock_uow: AsyncMock, mock_password_hasher: MagicMock) -> None:
    """Verify that attempting to update a non-existent user raises an exception.

    Args:
        mock_uow: The mocked Unit of Work.
        mock_password_hasher: The mocked password hasher.

    """
    mock_uow.users.get_by_id.return_value = None
    use_case = UpdateUserUseCase(mock_uow, mock_password_hasher)
    request = UserUpdateRequest(full_name="Updated Name")
    random_id = uuid.uuid4()

    with pytest.raises(UserNotFoundError):
        await use_case.execute(random_id, request)


# --- DeleteUserUseCase Tests ---
@pytest.mark.asyncio
async def test_delete_user_success(mock_uow: AsyncMock, sample_user_entity: UserEntity) -> None:
    """Verify that an existing user is successfully deleted.

    Args:
        mock_uow: The mocked Unit of Work.
        sample_user_entity: The predefined test user entity.

    """
    mock_uow.users.get_by_id.return_value = sample_user_entity
    use_case = DeleteUserUseCase(mock_uow)

    await use_case.execute(sample_user_entity.id)

    mock_uow.users.delete.assert_called_once_with(sample_user_entity.id)
    mock_uow.commit.assert_called_once()


@pytest.mark.asyncio
async def test_delete_user_not_found(mock_uow: AsyncMock) -> None:
    """Verify that attempting to delete a non-existent user raises an exception.

    Args:
        mock_uow: The mocked Unit of Work.

    """
    mock_uow.users.get_by_id.return_value = None
    use_case = DeleteUserUseCase(mock_uow)
    random_id = uuid.uuid4()

    with pytest.raises(UserNotFoundError):
        await use_case.execute(random_id)
