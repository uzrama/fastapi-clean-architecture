import uvicorn

from src.bootstrap.config.settings import Settings
from src.bootstrap.logging.setup import setup_logging

if __name__ == "__main__":
    settings = Settings()

    setup_logging()
    uvicorn.run(
        "src.bootstrap.app:create_app",
        host=settings.app_config.host,
        port=settings.app_config.port,
        reload=settings.app_config.debug,
        factory=True,
        log_config=None,
    )
