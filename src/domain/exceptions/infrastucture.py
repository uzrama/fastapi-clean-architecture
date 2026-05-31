from src.domain.exceptions.base import DomainException


class DatabaseConnectionError(DomainException):
    """Raise when the application cannot connect to the database."""

    def __init__(self, message: str = "Failed to connect to the database."):
        """Initialize exception with an optional custom message."""
        super().__init__(message)


class CacheConnectionError(DomainException):
    """Raise when the application cannot connect to the cache service."""

    def __init__(self, message: str = "Failed to connect to the cache service."):
        """Initialize exception with an optional custom message."""
        super().__init__(message)
