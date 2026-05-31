import uuid
from typing import Annotated

from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter, Depends, status

from src.application.common.dto.pagination import PaginationQuery
from src.application.users.dto.user import (
    SignUpRequest,
    UserDetailResponse,
    UsersListResponse,
    UserUpdateRequest,
)
from src.application.users.use_cases import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUsersUseCase,
    GetUserUseCase,
    UpdateUserUseCase,
)

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", status_code=status.HTTP_201_CREATED)
@inject
async def create_user(
    request: SignUpRequest,
    use_case: FromDishka[CreateUserUseCase],
) -> UserDetailResponse:
    """Register a new user in the system.

    Accept user registration details, validate them, and create a new
    user account. Passwords will be securely hashed.
    """
    return await use_case.execute(request)


@router.get("/{user_id}", status_code=status.HTTP_200_OK)
@inject
async def get_user(
    user_id: uuid.UUID,
    use_case: FromDishka[GetUserUseCase],
) -> UserDetailResponse:
    """Retrieve a specific user's details by their unique identifier."""
    return await use_case.execute(user_id)


@router.get("/", status_code=status.HTTP_200_OK)
@inject
async def get_users(
    query: Annotated[PaginationQuery, Depends()],
    use_case: FromDishka[GetUsersUseCase],
) -> UsersListResponse:
    """Retrieve a paginated list of all users in the system."""
    return await use_case.execute(query)


@router.patch("/{user_id}", status_code=status.HTTP_200_OK)
@inject
async def update_user(
    user_id: uuid.UUID,
    request: UserUpdateRequest,
    use_case: FromDishka[UpdateUserUseCase],
) -> UserDetailResponse:
    """Update an existing user's details.

    Modify attributes such as the user's full name or password.
    """
    return await use_case.execute(user_id, request)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
@inject
async def delete_user(
    user_id: uuid.UUID,
    use_case: FromDishka[DeleteUserUseCase],
) -> None:
    """Permanently remove a user from the system."""
    await use_case.execute(user_id)
