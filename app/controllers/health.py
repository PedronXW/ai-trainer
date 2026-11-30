from fastapi import APIRouter

from app.services.health_service import HealthService

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return HealthService().status()