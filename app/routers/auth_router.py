from fastapi import APIRouter

from app.schema.auth_schema import (
    RegisterRequest,
    MessageResponse
)
from app.service import auth_service
import math
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post(
    "/register",
    response_model=MessageResponse,
    status_code=201
)
async def register(request: RegisterRequest):
    return await auth_service.register(request)