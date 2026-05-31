import uuid
from typing import Protocol


class BaseRepositoryProtocol[EntityType](Protocol):
    """Define a generic contract for foundational data access operations.

    Provide a standard set of CRUD operations applicable to any domain entity.
    This ensures consistency across repositories and reduces boilerplate code,
    while keeping the application core independent of database implementations.
    """

    async def add(self, entity: EntityType, /) -> EntityType:
        """Persist a newly created entity to the underlying storage layer.

        Args:
            entity: The domain entity to be saved.

        Returns:
            EntityType: The persisted entity, which may include storage-assigned
                attributes such as generated primary keys or timestamps.

        """
        ...

    async def get_by_id(self, entity_id: uuid.UUID, /) -> EntityType | None:
        """Retrieve a specific entity using its unique identifier.

        Args:
            entity_id: The UUID of the requested entity.

        Returns:
            EntityType | None: The matching domain entity if found, otherwise None.

        """
        ...

    async def get_all(self, limit: int, offset: int) -> tuple[list[EntityType], int]:
        """Fetch a paginated collection of entities from the storage layer.

        Args:
            limit: The maximum number of entities to return in the current batch.
            offset: The number of entities to skip before returning results.

        Returns:
            tuple[list[EntityType], int]: A tuple containing the list of retrieved entities
                and the total absolute count of these entities in the system.

        """
        ...

    async def update(self, entity: EntityType, /) -> EntityType:
        """Apply modifications from a domain entity to its stored record.

        Args:
            entity: The updated domain entity. Its unique identifier is used
                to locate the existing record to modify.

        Returns:
            EntityType: The successfully updated domain entity.

        """
        ...

    async def delete(self, entity_id: uuid.UUID, /) -> None:
        """Remove an entity from the storage layer permanently.

        Args:
            entity_id: The UUID of the entity to be deleted.

        """
        ...
