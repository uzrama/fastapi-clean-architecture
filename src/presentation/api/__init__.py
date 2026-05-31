from fastapi import APIRouter

from src.presentation.api import health
from src.presentation.api.v1.endpoints import users

api_v1_router = APIRouter(prefix="/v1")
api_v1_router.include_router(users.router)

__all__ = ["api_v1_router", "health"]
