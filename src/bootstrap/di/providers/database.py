from collections.abc import AsyncIterable

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from src.bootstrap.config.settings import Settings


class DatabaseProvider(Provider):
    """Provide database infrastructure dependencies.

    Initialize and manage the lifecycle of database engines and session
    factories, ensuring consistent connection handling and proper
    resource cleanup throughout the application.
    """

    @provide(scope=Scope.APP)
    def provide_engine(self, settings: Settings) -> AsyncEngine:
        """Initialize and provide a SQLAlchemy asynchronous engine.

        Configure the engine using PostgreSQL and Alchemy settings,
        including connection string, SQL echoing, and connection pool sizing.

        Args:
            settings: The global application settings containing database
                and alchemy configurations.

        Returns:
            AsyncEngine: A configured SQLAlchemy asynchronous engine instance.

        """
        return create_async_engine(
            settings.postgres.build_url(), echo=settings.alchemy.echo, pool_size=settings.alchemy.pool_size
        )

    @provide(scope=Scope.APP)
    def provide_sessionmaker(self, engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
        """Create and provide an asynchronous session factory.

        Initialize the session maker bound to the provided engine to produce
        AsyncSession instances for database operations.

        Args:
            engine: The active SQLAlchemy asynchronous engine.

        Returns:
            async_sessionmaker[AsyncSession]: A factory for creating new
                asynchronous sessions.

        """
        return async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

    @provide(scope=Scope.REQUEST)
    async def provide_session(self, sessionmaker: async_sessionmaker[AsyncSession]) -> AsyncIterable[AsyncSession]:
        """Provide an asynchronous database session for the current request scope.

        Manage the lifecycle of an AsyncSession, ensuring it is properly
        opened before the request processing and automatically closed
        after the response is generated.

        Args:
            sessionmaker: The factory used to create database sessions.

        Yields:
            AsyncIterable[AsyncSession]: An active asynchronous database session.

        """
        async with sessionmaker() as session:
            yield session
