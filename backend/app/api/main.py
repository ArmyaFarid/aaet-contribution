from fastapi import APIRouter

from app.api.routes import accounts, login, promotions, schools, utils

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(accounts.router)
api_router.include_router(schools.router)
api_router.include_router(promotions.router)
api_router.include_router(utils.router)
