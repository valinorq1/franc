from fastapi import APIRouter
from .endpoints import cards, card_views, admin

api_router = APIRouter()

api_router.include_router(cards.router, prefix="/cards", tags=["cards"])

# Web views router (without /api/v1 prefix)
web_router = APIRouter()
web_router.include_router(card_views.router, tags=["card-views"])
web_router.include_router(admin.router, tags=["admin"])
