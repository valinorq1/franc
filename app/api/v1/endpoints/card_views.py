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
    cards = crud_card.get_cards(db, skip=0, limit=1000)
    
    # Get unique values for filter dropdowns
    all_cards = crud_card.get_cards(db, skip=0, limit=10000)
    
    # Extract unique values
    document_types = sorted(set(card.document_type for card in all_cards if card.document_type))
    countries = sorted(set(card.country for card in all_cards if card.country))
    civilities = sorted(set(card.civility for card in all_cards if card.civility))
    seniorities = sorted(set(card.seniority for card in all_cards if card.seniority))
    
    # French departments (domiciles)
    domiciles = [
        "01 : Ain", "02 : Aisne", "03 : Allier", "04 : Alpes-de-Haute-Provence",
        "05 : Hautes-Alpes", "06 : Alpes-Maritimes", "07 : Ardèche", "08 : Ardennes",
        "09 : Ariège", "10 : Aube", "11 : Aude", "12 : Aveyron",
        "13 : Bouches-du-Rhône", "14 : Calvados", "15 : Cantal", "16 : Charente",
        "17 : Charente-Maritime", "18 : Cher", "19 : Corrèze", "2A : Corse-du-Sud",
        "2B : Haute-Corse", "21 : Côte-d'Or", "22 : Côtes-d'Armor", "23 : Creuse",
        "24 : Dordogne", "25 : Doubs", "26 : Drôme", "27 : Eure",
        "28 : Eure-et-Loir", "29 : Finistère", "30 : Gard", "31 : Haute-Garonne",
        "32 : Gers", "33 : Gironde", "34 : Hérault", "35 : Ille-et-Vilaine",
        "36 : Indre", "37 : Indre-et-Loire", "38 : Isère", "39 : Jura",
        "40 : Landes", "41 : Loir-et-Cher", "42 : Loire", "43 : Haute-Loire",
        "44 : Loire-Atlantique", "45 : Loiret", "46 : Lot", "47 : Lot-et-Garonne",
        "48 : Lozère", "49 : Maine-et-Loire", "50 : Manche", "51 : Marne",
        "52 : Haute-Marne", "53 : Mayenne", "54 : Meurthe-et-Moselle", "55 : Meuse",
        "56 : Morbihan", "57 : Moselle", "58 : Nièvre", "59 : Nord",
        "60 : Oise", "61 : Orne", "62 : Pas-de-Calais", "63 : Puy-de-Dôme",
        "64 : Pyrénées-Atlantiques", "65 : Hautes-Pyrénées", "66 : Pyrénées-Orientales",
        "67 : Bas-Rhin", "68 : Haut-Rhin", "69 : Rhône", "70 : Haute-Saône",
        "71 : Saône-et-Loire", "72 : Sarthe", "73 : Savoie", "74 : Haute-Savoie",
        "75 : Paris", "76 : Seine-Maritime", "77 : Seine-et-Marne", "78 : Yvelines",
        "79 : Deux-Sèvres", "80 : Somme", "81 : Tarn", "82 : Tarn-et-Garonne",
        "83 : Var", "84 : Vaucluse", "85 : Vendée", "86 : Vienne",
        "87 : Haute-Vienne", "88 : Vosges", "89 : Yonne", "90 : Territoire de Belfort",
        "91 : Essonne", "92 : Hauts-de-Seine", "93 : Seine-Saint-Denis", "94 : Val-de-Marne",
        "95 : Val-d'Oise", "971 : Guadeloupe", "972 : Martinique", "973 : Guyane",
        "974 : La Réunion", "976 : Mayotte"
    ]
    
    return templates.TemplateResponse(
        "cards.html",
        {
            "request": request,
            "cards": cards,
            "document_types": document_types,
            "countries": countries,
            "civilities": civilities,
            "seniorities": seniorities,
            "domiciles": domiciles
        }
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
