from typing import final

from src.application.common.interfaces.cache import CacheGatewayProtocol
from src.application.common.interfaces.db import DatabaseGatewayProtocol
from src.application.health.dto.result import HealthResult


@final
class CheckHealthUseCase:
    """Represent the business logic for verifying application health.

    Coordinate the gathering of health status information and consolidate
    it into a standardized response for the presentation layer.
    """

    def __init__(
        self, app_name: str, app_version: str, db_gateway: DatabaseGatewayProtocol, cache_gateway: CacheGatewayProtocol
    ):
        """Initialize the use case with application metadata.

        Args:
            app_name: The human-readable name of the application.
            app_version: The semantic version string of the application.
            db_gateway: The protocol for database connectivity checks.
            cache_gateway: The protocol for cache connectivity checks.

        """
        self.app_name = app_name
        self.app_version = app_version
        self.db_gateway = db_gateway
        self.cache_gateway = cache_gateway

    async def execute(self) -> HealthResult:
        """Execute the health check logic for the application and its subsystems.

        Verify connectivity to the database and cache services, consolidate
        their statuses with application metadata, and return the final
        health report.

        Returns:
            HealthResult: A detailed object containing the status of the
                application and all checked infrastructure components.

        """
        # Perform concurrent or sequential checks on subsystems
        db_healthy = await self.db_gateway.check_connection()
        cache_healthy = await self.cache_gateway.check_connection()
        # Determine overall status based on subsystem health
        overall_status = "ok" if db_healthy and cache_healthy else "error"
        return HealthResult(
            status=overall_status,
            app_name=self.app_name,
            version=self.app_version,
            db="ok" if db_healthy else "down",
            cache="ok" if cache_healthy else "down",
        )
