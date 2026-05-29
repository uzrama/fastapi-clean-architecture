from fastapi import APIRouter

from src.presentation.api import health

api_v1_router = APIRouter(prefix="/v1")

__all__ = ["api_v1_router", "health"]
