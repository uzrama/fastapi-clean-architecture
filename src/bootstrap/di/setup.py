from dishka import AsyncContainer, make_async_container

from src.bootstrap.di.providers.cache import CacheProvider
from src.bootstrap.di.providers.database import DatabaseProvider
from src.bootstrap.di.providers.health import HealthProvider
from src.bootstrap.di.providers.settings import SettingsProvider
from src.bootstrap.di.providers.users import UsersProvider


def setup_di() -> AsyncContainer:
    """Initialize and configure the asynchronous dependency injection container.

    Creates an instance of the Dishka AsyncContainer by registering necessary
    providers, such as SettingsProvider, to manage application-wide dependencies.

    Returns:
        AsyncContainer: The fully configured asynchronous DI container.

    """
    _container = make_async_container(
        SettingsProvider(),
        HealthProvider(),
        CacheProvider(),
        DatabaseProvider(),
        UsersProvider(),
    )

    return _container
