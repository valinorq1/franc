from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.crud import card as crud_card
from app.schemas.card import CardCreate, CardUpdate, CardResponse
from app.schemas.filters import CardFilters


router = APIRouter()


@router.get("/", response_model=List[CardResponse])
def get_cards(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    status: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all cards with optional filtering"""
    if search or status:
        cards = crud_card.search_cards(db, search_term=search, status=status, skip=skip, limit=limit)
    else:
        cards = crud_card.get_cards(db, skip=skip, limit=limit)
    return cards


@router.get("/count")
def get_cards_count(db: Session = Depends(get_db)):
    """Get total count of cards"""
    count = crud_card.get_cards_count(db)
    return {"count": count}


@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    """Get database statistics"""
    total = crud_card.get_cards_count(db)
    
    # Count by status
    cards = crud_card.get_cards(db, limit=10000)
    status_counts = {}
    total_price = 0.0
    
    for card in cards:
        status_counts[card.status] = status_counts.get(card.status, 0) + 1
        total_price += card.price or 0
    
    return {
        "total_cards": total,
        "total_revenue": total_price,
        "by_status": status_counts
    }


@router.get("/{card_id}", response_model=CardResponse)
def get_card(card_id: int, db: Session = Depends(get_db)):
    """Get card by ID"""
    card = crud_card.get_card_by_id(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card


@router.get("/pack/{pack_id}", response_model=CardResponse)
def get_card_by_pack_id(pack_id: str, db: Session = Depends(get_db)):
    """Get card by pack_id"""
    card = crud_card.get_card_by_pack_id(db, pack_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card


@router.post("/", response_model=CardResponse)
def create_card(card: CardCreate, db: Session = Depends(get_db)):
    """Create a new card"""
    # Check if pack_id already exists
    existing = crud_card.get_card_by_pack_id(db, card.pack_id)
    if existing:
        raise HTTPException(status_code=400, detail="Card with this pack_id already exists")
    
    return crud_card.create_card(db, card)


@router.put("/{card_id}", response_model=CardResponse)
def update_card(card_id: int, card_update: CardUpdate, db: Session = Depends(get_db)):
    """Update an existing card"""
    card = crud_card.update_card(db, card_id, card_update)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return card


@router.delete("/{card_id}")
def delete_card(card_id: int, db: Session = Depends(get_db)):
    """Delete a card"""
    success = crud_card.delete_card(db, card_id)
    if not success:
        raise HTTPException(status_code=404, detail="Card not found")
    return {"message": "Card deleted successfully"}


@router.post("/filter", response_model=List[CardResponse])
def filter_cards(
    filters: CardFilters = Body(...),
    db: Session = Depends(get_db)
):
    """Filter cards with advanced filters"""
    filter_dict = filters.model_dump(exclude_unset=True)
    cards = crud_card.filter_cards(db, filter_dict)
    return cards
