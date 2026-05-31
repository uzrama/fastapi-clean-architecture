import uuid
from datetime import UTC, datetime
from typing import final, override


@final
class UserEntity:
    """Represent a user within the core business domain.

    Carry all essential business attributes of a user independently of
    database or framework implementations.
    """

    def __init__(  # noqa: PLR0913
        self,
        id: uuid.UUID,
        email: str,
        hashed_password: str,
        full_name: str | None = None,
        is_active: bool = True,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        """Initialize the UserEntity with essential business attributes."""
        self.id = id
        self.email = email
        self.hashed_password = hashed_password
        self.full_name = full_name
        self.is_active = is_active
        self.created_at = created_at or datetime.now(UTC)
        self.updated_at = updated_at or datetime.now(UTC)

    @override
    def __eq__(self, other: object) -> bool:
        """Verify equality based on the unique entity ID."""
        if not isinstance(other, UserEntity):
            return NotImplemented
        return self.id == other.id

    @override
    def __hash__(self) -> int:
        """Generate a hash value based on the unique entity ID.

        Enable the entity to be used in hash-based collections like sets
        and dictionaries.
        """
        return hash(self.id)
