from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Dict, Any


class TaxInfo(BaseModel):
    """Tax information structure"""
    year: Optional[int] = None
    income: Optional[float] = None
    parts: Optional[float] = None
    domicile: Optional[int] = None
    pdf: bool = False


class PayRecord(BaseModel):
    """Pay record structure"""
    year: Optional[int] = None
    month: Optional[str] = None
    amount: Optional[float] = None


class CardBase(BaseModel):
    """Base Card schema"""
    pack_id: str = Field(..., min_length=1, max_length=50)
    status: str = Field(..., max_length=50)
    price: float = Field(..., ge=0)
    comment: Optional[str] = None
    
    # Identity
    document_type: Optional[str] = None
    quality: Optional[str] = None
    black_and_white: bool = False
    scan: bool = False
    birth_year: Optional[int] = None
    expiry_year: Optional[int] = None
    document_race: Optional[str] = None
    country: Optional[str] = None
    borders_visible: bool = False
    civility: Optional[str] = None
    additional_document: bool = False
    
    # Tax (JSON)
    tax_info: Optional[Dict[str, Any]] = None
    
    # Pay records (JSON)
    pay_records: Optional[List[Dict[str, Any]]] = None
    
    # Additional
    pay_pdf: bool = False
    qr_code: bool = False
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    seniority: Optional[str] = None
    has_iban: bool = False
    company_name: Optional[str] = None
    company_type: Optional[str] = None
    work_contract: Optional[str] = None
    created_by: Optional[str] = None


class CardCreate(CardBase):
    """Schema for creating a card"""
    pass


class CardUpdate(BaseModel):
    """Schema for updating a card"""
    pack_id: Optional[str] = None
    status: Optional[str] = None
    price: Optional[float] = None
    comment: Optional[str] = None
    document_type: Optional[str] = None
    quality: Optional[str] = None
    black_and_white: Optional[bool] = None
    scan: Optional[bool] = None
    birth_year: Optional[int] = None
    expiry_year: Optional[int] = None
    document_race: Optional[str] = None
    country: Optional[str] = None
    borders_visible: Optional[bool] = None
    civility: Optional[str] = None
    additional_document: Optional[bool] = None
    tax_info: Optional[Dict[str, Any]] = None
    pay_records: Optional[List[Dict[str, Any]]] = None
    pay_pdf: Optional[bool] = None
    qr_code: Optional[bool] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    seniority: Optional[str] = None
    has_iban: Optional[bool] = None
    company_name: Optional[str] = None
    company_type: Optional[str] = None
    work_contract: Optional[str] = None


class CardInDB(CardBase):
    """Schema for card in database"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class CardResponse(CardInDB):
    """Schema for card API response"""
    pass
