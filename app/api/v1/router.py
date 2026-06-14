from fastapi import APIRouter
<<<<<<< HEAD
from app.api.v1.endpoints import health

# ⏳ Temporairement commenté en attendant que Borja pousse son fichier "optimization.py" sur GitHub
# from app.api.v1.endpoints import optimization

api_router = APIRouter()

# 🏥 Route de santé (Pascal) - Opérationnelle et testée !
api_router.include_router(health.router, tags=["System / Health"])

# 🚚 Route d'optimisation (Borja) - Sera activée dès que Borja aura pushé son code
# api_router.include_router(optimization.router, prefix="/optimization", tags=["optimization"])
=======
from app.api.v1.endpoints.optimization import router as optimization_router

api_router = APIRouter()

# Branchement officiel corrigé
api_router.include_router(optimization_router, prefix="/optimization", tags=["optimization"])
>>>>>>> origin/feat/optimization-borja
