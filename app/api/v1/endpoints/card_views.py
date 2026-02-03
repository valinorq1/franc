import os
from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import card as crud_card
from app.models.card import Card
from .filters import format_month, format_price

router = APIRouter()

# Create templates instance
current_file = os.path.abspath(__file__)
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(current_file)))))
templates_dir = os.path.join(project_root, "templates")
templates = Jinja2Templates(directory=templates_dir)

# Add custom filters
templates.env.filters['format_month'] = format_month
templates.env.filters['format_price'] = format_price


@router.get("/cards", response_class=HTMLResponse)
async def cards_list(request: Request, db: Session = Depends(get_db)):
    """Page with list of cards"""
    cards = crud_card.get_cards(db, skip=0, limit=100)
    return templates.TemplateResponse(
        "cards.html",
        {"request": request, "cards": cards}
    )


@router.get("/cards/{card_id}", response_class=HTMLResponse)
async def card_detail(request: Request, card_id: int, db: Session = Depends(get_db)):
    """Card detail page"""
    card = crud_card.get_card_by_id(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    
    return templates.TemplateResponse(
        "card_detail.html",
        {"request": request, "card": card}
    )
