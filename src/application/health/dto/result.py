from dataclasses import dataclass


@dataclass
class HealthResult:
    """Represent the consolidated result of an application health check.

    Carry the operational status and metadata of the application to be
    processed by the presentation layer.

    Attributes:
        status: The overall health status (e.g., 'ok', 'error').
        app_name: The configured name of the application.
        version: The semantic version string of the application.

    """

    status: str
    app_name: str
    version: str
    db: str
    cache: str
