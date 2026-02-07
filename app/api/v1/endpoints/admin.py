"""Admin routes for Card management"""
from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pathlib import Path
from typing import Optional
import json

from app.database import get_db
from app.crud import card as crud_card
from app.schemas.card import CardCreate, CardUpdate

# Setup templates
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter()


@router.get("/admin", response_class=HTMLResponse)
async def admin_list(request: Request, db: Session = Depends(get_db)):
    """Admin page - list all cards"""
    cards = crud_card.get_cards(db, skip=0, limit=1000)
    return templates.TemplateResponse(
        "admin/list.html",
        {"request": request, "cards": cards}
    )


@router.get("/admin/check-pack-id/{pack_id}")
async def check_pack_id(
    pack_id: str, 
    exclude_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Check if pack_id already exists (optionally excluding a specific card ID)"""
    existing_card = crud_card.get_card_by_pack_id(db, pack_id)
    
    # If card exists and it's not the one being edited
    if existing_card and (exclude_id is None or existing_card.id != exclude_id):
        return {"exists": True, "card_id": existing_card.id}
    
    return {"exists": False}


@router.get("/admin/create", response_class=HTMLResponse)
async def admin_create_form(request: Request):
    """Admin page - create new card form"""
    return templates.TemplateResponse(
        "admin/form.html",
        {"request": request, "card": None, "mode": "create"}
    )


@router.get("/admin/edit/{card_id}", response_class=HTMLResponse)
async def admin_edit_form(request: Request, card_id: int, db: Session = Depends(get_db)):
    """Admin page - edit card form"""
    card = crud_card.get_card(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    
    return templates.TemplateResponse(
        "admin/form.html",
        {"request": request, "card": card, "mode": "edit"}
    )


@router.post("/admin/create")
async def admin_create_card(
    request: Request,
    db: Session = Depends(get_db),
    pack_id: str = Form(...),
    status: str = Form(...),
    price: float = Form(...),
    comment: Optional[str] = Form(None),
    civility: Optional[str] = Form(None),
    document_type: Optional[str] = Form(None),
    quality: Optional[str] = Form(None),
    black_and_white: bool = Form(False),
    scan_id_type: Optional[str] = Form(None),
    birth_year: Optional[int] = Form(None),
    expiry_year: Optional[int] = Form(None),
    document_race: Optional[str] = Form(None),
    country: Optional[str] = Form(None),
    borders_visible: bool = Form(False),
    additional_document: bool = Form(False),
    tax_year: Optional[int] = Form(None),
    tax_income: Optional[float] = Form(None),
    tax_parts: Optional[float] = Form(None),
    tax_domicile: Optional[int] = Form(None),
    tax_pdf: bool = Form(False),
    pay_records_json: Optional[str] = Form(None),
    pay_pdf: bool = Form(False),
    qr_code: bool = Form(False),
    bank_code: Optional[str] = Form(None),
    bank_name: Optional[str] = Form(None),
    seniority: Optional[str] = Form(None),
    has_iban: bool = Form(False),
    company_name: Optional[str] = Form(None),
    company_type: Optional[str] = Form(None),
    work_contract: Optional[str] = Form(None),
):
    """Create new card"""
    # Prepare tax_info
    tax_info = None
    if tax_year or tax_income:
        tax_info = {
            "year": tax_year,
            "income": tax_income,
            "parts": tax_parts,
            "domicile": tax_domicile,
            "pdf": tax_pdf
        }
    
    # Prepare pay_records
    pay_records = None
    if pay_records_json:
        try:
            pay_records = json.loads(pay_records_json)
        except:
            pay_records = None
    
    # Convert scan_id_type to boolean scan
    scan = scan_id_type == "SCAN" if scan_id_type else False
    
    # Create card
    card_data = CardCreate(
        pack_id=pack_id,
        status=status,
        price=price,
        comment=comment,
        document_type=document_type,
        quality=quality,
        black_and_white=black_and_white,
        scan=scan,
        birth_year=birth_year,
        expiry_year=expiry_year,
        document_race=document_race,
        country=country,
        borders_visible=borders_visible,
        civility=civility,
        additional_document=additional_document,
        tax_info=tax_info,
        pay_records=pay_records,
        pay_pdf=pay_pdf,
        qr_code=qr_code,
        bank_code=bank_code,
        bank_name=bank_name,
        seniority=seniority,
        has_iban=has_iban,
        company_name=company_name,
        company_type=company_type,
        work_contract=work_contract
    )
    
    crud_card.create_card(db, card_data)
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/admin/edit/{card_id}")
async def admin_update_card(
    card_id: int,
    request: Request,
    db: Session = Depends(get_db),
    pack_id: str = Form(...),
    status: str = Form(...),
    price: float = Form(...),
    comment: Optional[str] = Form(None),
    
    # Identity fields
    document_type: Optional[str] = Form(None),
    quality: Optional[str] = Form(None),
    black_and_white: bool = Form(False),
    scan_id_type: Optional[str] = Form(None),
    birth_year: Optional[int] = Form(None),
    expiry_year: Optional[int] = Form(None),
    document_race: Optional[str] = Form(None),
    country: Optional[str] = Form(None),
    borders_visible: bool = Form(False),
    civility: Optional[str] = Form(None),
    additional_document: bool = Form(False),
    
    # Tax info JSON
    tax_year: Optional[int] = Form(None),
    tax_income: Optional[float] = Form(None),
    tax_parts: Optional[float] = Form(None),
    tax_domicile: Optional[int] = Form(None),
    tax_pdf: bool = Form(False),
    
    # Pay records JSON (as string)
    pay_records_json: Optional[str] = Form(None),
    
    # Additional fields
    pay_pdf: bool = Form(False),
    qr_code: bool = Form(False),
    bank_code: Optional[str] = Form(None),
    bank_name: Optional[str] = Form(None),
    seniority: Optional[str] = Form(None),
    has_iban: bool = Form(False),
    company_name: Optional[str] = Form(None),
    company_type: Optional[str] = Form(None),
    work_contract: Optional[str] = Form(None),
):
    """Update existing card"""
    
    # Prepare tax_info
    tax_info = None
    if tax_year or tax_income:
        tax_info = {
            "year": tax_year,
            "income": tax_income,
            "parts": tax_parts,
            "domicile": tax_domicile,
            "pdf": tax_pdf
        }
    
    # Prepare pay_records
    pay_records = None
    if pay_records_json:
        try:
            pay_records = json.loads(pay_records_json)
        except:
            pay_records = None
    
    # Convert scan_id_type to boolean scan
    scan = scan_id_type == "SCAN" if scan_id_type else False
    
    # Update card
    card_data = CardUpdate(
        pack_id=pack_id,
        status=status,
        price=price,
        comment=comment,
        document_type=document_type,
        quality=quality,
        black_and_white=black_and_white,
        scan=scan,
        birth_year=birth_year,
        expiry_year=expiry_year,
        document_race=document_race,
        country=country,
        borders_visible=borders_visible,
        civility=civility,
        additional_document=additional_document,
        tax_info=tax_info,
        pay_records=pay_records,
        pay_pdf=pay_pdf,
        qr_code=qr_code,
        bank_code=bank_code,
        bank_name=bank_name,
        seniority=seniority,
        has_iban=has_iban,
        company_name=company_name,
        company_type=company_type,
        work_contract=work_contract
    )
    
    crud_card.update_card(db, card_id, card_data)
    return RedirectResponse(url="/admin", status_code=303)


@router.post("/admin/delete/{card_id}")
async def admin_delete_card(card_id: int, db: Session = Depends(get_db)):
    """Delete card"""
    crud_card.delete_card(db, card_id)
    return RedirectResponse(url="/admin", status_code=303)
