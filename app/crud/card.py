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


def filter_cards(
    db: Session,
    filters: dict
) -> List[Card]:
    """Advanced filtering for cards"""
    from sqlalchemy import and_, or_, cast, Float
    
    query = db.query(Card)
    conditions = []
    
    # Basic filters
    if filters.get('search'):
        conditions.append(Card.pack_id.ilike(f"%{filters['search']}%"))
    
    if filters.get('status'):
        conditions.append(Card.status == filters['status'])
    
    # Identity filters
    if filters.get('document_type'):
        conditions.append(Card.document_type == filters['document_type'])
    
    if filters.get('country'):
        conditions.append(Card.country == filters['country'])
    
    if filters.get('person_type'):
        person_types = filters['person_type']
        type_conditions = []
        for ptype in person_types:
            type_conditions.append(Card.document_race == ptype)
        if type_conditions:
            conditions.append(or_(*type_conditions))
    
    if filters.get('civility'):
        conditions.append(Card.civility == filters['civility'])
    
    # Birth year range
    if filters.get('birth_year_from'):
        conditions.append(Card.birth_year >= filters['birth_year_from'])
    
    if filters.get('birth_year_to'):
        conditions.append(Card.birth_year <= filters['birth_year_to'])
    
    # Tax filters (JSON field)
    if filters.get('taxable_income_from'):
        conditions.append(
            cast(Card.tax_info['income'], Float) >= filters['taxable_income_from']
        )
    
    if filters.get('taxable_income_to'):
        conditions.append(
            cast(Card.tax_info['income'], Float) <= filters['taxable_income_to']
        )
    
    if filters.get('tax_parts') is not None:
        conditions.append(
            cast(Card.tax_info['parts'], Float) == filters['tax_parts']
        )
    
    if filters.get('domicile'):
        conditions.append(Card.tax_info['domicile'].astext == str(filters['domicile']))
    
    # Work filters
    if filters.get('seniority'):
        conditions.append(Card.seniority == filters['seniority'])
    
    if filters.get('contract_type'):
        conditions.append(Card.work_contract == filters['contract_type'])
    
    # Document filters
    if filters.get('has_rib') is not None:
        conditions.append(Card.has_iban == filters['has_rib'])
    
    if filters.get('has_qr_code') is not None:
        conditions.append(Card.qr_code == filters['has_qr_code'])
    
    # PDF filters
    if filters.get('identity_scan') is not None:
        conditions.append(Card.scan == filters['identity_scan'])
    
    if filters.get('tax_pdf') is not None:
        conditions.append(Card.tax_info['pdf'].astext == ('true' if filters['tax_pdf'] else 'false'))
    
    if filters.get('pay_pdf') is not None:
        conditions.append(Card.pay_pdf == filters['pay_pdf'])
    
    # Price filters
    if filters.get('min_price') is not None:
        conditions.append(Card.price >= filters['min_price'])
    
    if filters.get('max_price') is not None:
        conditions.append(Card.price <= filters['max_price'])
    
    # Apply all conditions
    if conditions:
        query = query.filter(and_(*conditions))
    
    # Pagination
    skip = filters.get('skip', 0)
    limit = filters.get('limit', 100)
    
    return query.offset(skip).limit(limit).all()
