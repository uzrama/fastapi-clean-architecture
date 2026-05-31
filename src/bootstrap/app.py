from contextlib import asynccontextmanager

from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError

from src.bootstrap.di.setup import setup_di
from src.domain.exceptions.users import UserAlreadyExistsError, UserNotFoundError
from src.presentation.api import api_v1_router, health
from src.presentation.api import exceptions as exc_handler


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage the lifecycle of FastAPI application dependencies.

    Execute once when the application starts and stops. Responsible for
    cleaning up resources, specifically closing the Dishka DI container
    stored in the application state.

    Args:
        app: The FastAPI application instance.

    """
    yield
    # Close container and release resources
    await app.state.dishka_container.close()


def _include_middlewares(app: FastAPI) -> None:
    """Register application middlewares.

    Args:
        app: The FastAPI application instance.

    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def _include_routers(app: FastAPI) -> None:
    """Register application routers.

    Args:
        app: The FastAPI application instance.

    """
    app.include_router(health.router)
    app.include_router(api_v1_router)


# TODO: FIX WARNING BASEDPYRIGHT
def _include_exception_handlers(app: FastAPI) -> None:
    """Register exception handlers for domain exceptions."""
    app.add_exception_handler(UserNotFoundError, exc_handler.user_not_found_handler)  # pyright: ignore[reportArgumentType]
    app.add_exception_handler(UserAlreadyExistsError, exc_handler.user_exists_handler)  # pyright: ignore[reportArgumentType]
    app.add_exception_handler(SQLAlchemyError, exc_handler.database_error_handler)


def create_app() -> FastAPI:
    """Create and configure a FastAPI application instance.

    Sets up dependency injection container, middleware, exception handlers,
    routers, and integrates Dishka for automatic dependency injection.

    Returns:
        FastAPI: Configured FastAPI application ready to serve requests

    """
    # Initialize dependency injection container
    # Registers all services, repositories, database connections, etc.
    container = setup_di()

    # Create FastAPI app with custom lifespan manager
    # Lifespan handles container startup/shutdown
    app = FastAPI(lifespan=lifespan)

    # Add middleware (CORS, authentication, logging, etc.)
    _include_middlewares(app)

    # Register global exception handlers
    _include_exception_handlers(app)

    # Mount API routers (endpoints)
    _include_routers(app)

    # Integrate DI container with FastAPI via Dishka
    # Enables using Depends() with container-managed dependencies
    setup_dishka(container, app)

    return app
