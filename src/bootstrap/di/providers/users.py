from typing import final

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.application.users.interfaces.password import PasswordHasherProtocol
from src.application.users.use_cases import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUsersUseCase,
    GetUserUseCase,
    UpdateUserUseCase,
)
from src.infrastructure.auth.hashing import BcryptPasswordHasher
from src.infrastructure.database.uow import SQLAlchemyUnitOfWork


@final
class UsersProvider(Provider):
    """Provide dependencies related to user management.

    Register the password hasher, Unit of Work, and all user-related
    use cases with the dependency injection container.
    """

    @provide(scope=Scope.APP)
    def provide_password_hasher(self) -> PasswordHasherProtocol:
        """Provide a secure password hasher instance."""
        return BcryptPasswordHasher()

    @provide(scope=Scope.REQUEST)
    def provide_uow(self, session: AsyncSession) -> UnitOfWorkProtocol:
        """Provide the Unit of Work for managing database transactions."""
        return SQLAlchemyUnitOfWork(session)

    # Register Use Cases (Scoped to the Request)
    provide_create_user_uc = provide(CreateUserUseCase, scope=Scope.REQUEST)
    provide_get_user_uc = provide(GetUserUseCase, scope=Scope.REQUEST)
    provide_get_users_uc = provide(GetUsersUseCase, scope=Scope.REQUEST)
    provide_update_user_uc = provide(UpdateUserUseCase, scope=Scope.REQUEST)
    provide_delete_user_uc = provide(DeleteUserUseCase, scope=Scope.REQUEST)
