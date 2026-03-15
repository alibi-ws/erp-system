from fastapi import APIRouter
from .main_routes import router as main_router
from .user_routes import router as user_router


api_router = APIRouter()
api_router.include_router(main_router, prefix="", tags=['main'])
api_router.include_router(user_router, prefix="/user", tags=["user"])
