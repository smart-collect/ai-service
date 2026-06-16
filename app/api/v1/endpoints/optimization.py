from fastapi import APIRouter
import time
from app.services.tour_optimizer import optimiser_plus_proche_voisin, optimiser_2opt

router = APIRouter()

BACS_SIMULES = [
    {"id": 1, "nom": "Marché Central", "lat": 4.0415, "lng": 9.7045, "remplissage": 95},
    {"id": 2, "nom": "Akwa Palace", "lat": 4.0482, "lng": 9.6921, "remplissage": 85},
    {"id": 3, "nom": "Bonanjo Admin", "lat": 4.0441, "lng": 9.6865, "remplissage": 90},
    {"id": 4, "nom": "Rond-point Deïdo", "lat": 4.0620, "lng": 9.7010, "remplissage": 100},
    {"id": 5, "nom": "Ancien Dalip", "lat": 4.0455, "lng": 9.6950, "remplissage": 40},
]

@router.post("/tour")
async def generer_tournee_optimisee(payload: dict = None):
    start_time = time.time()
    
    bacs = payload.get("bacs", BACS_SIMULES) if payload else BACS_SIMULES
    base_lat = payload.get("base_lat", 4.0500) if payload else 4.0500
    base_lng = payload.get("base_lng", 9.7000) if payload else 9.7000
    
    tournee_initiale = optimiser_plus_proche_voisin(bacs, base_lat, base_lng)
    tournee_optimisee = optimiser_2opt(tournee_initiale, base_lat, base_lng)
    
    computation_time_ms = int((time.time() - start_time) * 1000)
    
    return {
        "status": "success",
        "computation_time_ms": computation_time_ms,
        "optimal_route": [
            {"id": b["id"], "nom": b["nom"], "lat": b["lat"], "lng": b["lng"], "remplissage": b["remplissage"]}
            for b in tournee_optimisee
        ]
    }