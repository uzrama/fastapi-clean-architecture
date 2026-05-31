from src.domain.exceptions.base import DomainException


class UserNotFoundError(DomainException):
    """Raised when a requested user cannot be found."""

    def __init__(self):
        """Initialize the exception with a default message."""
        super().__init__("User not found.")


class UserAlreadyExistsError(DomainException):
    """Raised when attempting to create a user that already exists."""

    def __init__(self):
        """Initialize the exception with a default message."""
        super().__init__("User with this email already exists.")
