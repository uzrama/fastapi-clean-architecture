from fastapi import Request, status
from fastapi.responses import JSONResponse

from src.domain.exceptions.users import UserAlreadyExistsError, UserNotFoundError


async def user_not_found_handler(_: Request, exc: UserNotFoundError) -> JSONResponse:
    """Return 404 Not Found when a user doesn't exist."""
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"message": exc.message})


async def user_exists_handler(_: Request, exc: UserAlreadyExistsError) -> JSONResponse:
    """Return 409 Conflict when creating a user with an existing email."""
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"message": exc.message})


async def database_error_handler(_: Request, e: Exception) -> JSONResponse:
    """Handle database connection or operational errors globally."""
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"message": "Service unavailable. Database connection error."},
    )
