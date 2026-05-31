from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter, status

from src.application.health.use_cases.check_health import CheckHealthUseCase

router = APIRouter(tags=["Health"])


@router.get("/", summary="Health check", status_code=status.HTTP_200_OK)
@inject
async def health_check(check_health_uc: FromDishka[CheckHealthUseCase]):
    """Health check endpoint to verify that the application is running."""
    return await check_health_uc.execute()
