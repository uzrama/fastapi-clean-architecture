import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserSchema(BaseModel):
    """Provide common user properties for validation."""

    email: EmailStr
    full_name: str | None = Field(None, max_length=255)


class SignUpRequest(UserSchema):
    """Validate data for new user registration."""

    password: str = Field(..., min_length=8, max_length=100)


class SignInRequest(BaseModel):
    """Validate data for user authentication."""

    email: EmailStr
    password: str


class UserUpdateRequest(BaseModel):
    """Validate data for updating an existing user profile."""

    full_name: str | None = Field(None, max_length=255)
    password: str | None = Field(None, min_length=8, max_length=100)


class UserDetailResponse(UserSchema):
    """Structure the response data for a single user."""

    id: uuid.UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class UsersListResponse(BaseModel):
    """Structure the paginated response for a list of users."""

    items: list[UserDetailResponse]
    total: int
