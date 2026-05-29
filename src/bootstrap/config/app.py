from src.bootstrap.config.base import EnvSettings


class AppConfig(EnvSettings, env_prefix="APP_"):
    """FastAPI configuration settings.

    Inherits from EnvSettings to automatically load values from environment
    variables, overriding the defaults when present.

    Attributes:
        NAME: Human-readable application name.
        VERSION: Semantic version string for API documentation.
        DEBUG: Toggles FastAPI's debug mode (disables during production).
        HOST: IP address or hostname for the uvicorn server.
        PORT: Network port where the application listens for requests.

    """

    name: str = "FastAPI application"
    version: str = "1.0"
    debug: bool = False
    reload: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
