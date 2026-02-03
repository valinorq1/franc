from sqlalchemy.orm import Session
from app.models.card import Card
from app.schemas.card import CardCreate, CardUpdate
from typing import Optional, List


def get_card(db: Session, card_id: int) -> Optional[Card]:
    """Get card by ID"""
    return db.query(Card).filter(Card.id == card_id).first()


def get_card_by_id(db: Session, card_id: int) -> Optional[Card]:
    """Get card by ID (alias for get_card)"""
    return get_card(db, card_id)


def get_card_by_pack_id(db: Session, pack_id: str) -> Optional[Card]:
    """Get card by pack_id"""
    return db.query(Card).filter(Card.pack_id == pack_id).first()


def get_cards(db: Session, skip: int = 0, limit: int = 100) -> List[Card]:
    """Get all cards with pagination"""
    return db.query(Card).offset(skip).limit(limit).all()


def get_cards_count(db: Session) -> int:
    """Get total count of cards"""
    return db.query(Card).count()


def get_cards_by_status(db: Session, status: str, skip: int = 0, limit: int = 100) -> List[Card]:
    """Get cards by status"""
    return db.query(Card).filter(Card.status == status).offset(skip).limit(limit).all()


def create_card(db: Session, card: CardCreate) -> Card:
    """Create a new card"""
    db_card = Card(**card.model_dump())
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card


def update_card(db: Session, card_id: int, card_update: CardUpdate) -> Optional[Card]:
    """Update an existing card"""
    db_card = get_card_by_id(db, card_id)
    if not db_card:
        return None
    
    update_data = card_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_card, field, value)
    
    db.commit()
    db.refresh(db_card)
    return db_card


def delete_card(db: Session, card_id: int) -> bool:
    """Delete a card"""
    db_card = get_card_by_id(db, card_id)
    if not db_card:
        return False
    
    db.delete(db_card)
    db.commit()
    return True


def search_cards(
    db: Session,
    search_term: Optional[str] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100
) -> List[Card]:
    """Search cards by pack_id or status"""
    query = db.query(Card)
    
    if search_term:
        query = query.filter(Card.pack_id.ilike(f"%{search_term}%"))
    
    if status:
        query = query.filter(Card.status == status)
    
    return query.offset(skip).limit(limit).all()
