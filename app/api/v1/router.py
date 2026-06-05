from fastapi import APIRouter
from app.api.v1.endpoints.optimization import router as optimization_router

api_router = APIRouter()

# Branchement officiel corrigé
api_router.include_router(optimization_router, prefix="/optimization", tags=["optimization"])