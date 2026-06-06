from fastapi import APIRouter

from app.api.routes import agents, health, places, relations, reports, rounds, settings, simulations

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(settings.router)
api_router.include_router(agents.router)
api_router.include_router(places.router)
api_router.include_router(simulations.router)
api_router.include_router(rounds.router)
api_router.include_router(relations.router)
api_router.include_router(reports.router)

