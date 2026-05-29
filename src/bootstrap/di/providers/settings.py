from dishka import Provider, Scope, provide

from src.bootstrap.config.settings import Settings


class SettingsProvider(Provider):
    """Provider for application configuration settings.

    Responsible for initializing and providing access to the global
    application settings within the DI container.
    """

    @provide(scope=Scope.APP)
    def provide_settings(self) -> Settings:
        """Initialize and return the application settings.

        Returns:
            Settings: An instance of the application configuration settings.

        """
        return Settings()
