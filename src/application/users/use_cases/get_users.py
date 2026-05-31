from typing import final

from src.application.common.dto.pagination import PaginationQuery
from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.application.users.dto.user import UserDetailResponse, UsersListResponse


@final
class GetUsersUseCase:
    """Handle the business logic for retrieving a paginated list of users."""

    def __init__(self, uow: UnitOfWorkProtocol):
        """Initialize the use case with required dependencies."""
        self.uow = uow

    async def execute(self, query: PaginationQuery) -> UsersListResponse:
        """Execute the use case to fetch multiple users.

        Args:
            query: The pagination parameters containing limit and offset.

        Returns:
            UsersListResponse: A paginated response containing a list of users
                and the total count of users in the system.

        """
        async with self.uow:
            users, total = await self.uow.users.get_all(query.limit, query.offset)
            return UsersListResponse(items=[UserDetailResponse.model_validate(u) for u in users], total=total)
