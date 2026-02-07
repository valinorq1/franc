from pydantic import BaseModel, Field
from typing import Optional, List


class CardFilters(BaseModel):
    """Advanced filters for card search"""
    
    # Basic filters
    search: Optional[str] = None
    status: Optional[str] = None
    
    # Identity filters
    document_type: Optional[str] = None
    country: Optional[str] = None
    person_type: Optional[List[str]] = None  # Black, Maghrébin
    civility: Optional[str] = None
    
    # Birth year range
    birth_year_from: Optional[int] = None
    birth_year_to: Optional[int] = None
    
    # Tax filters
    taxable_income_from: Optional[float] = None
    taxable_income_to: Optional[float] = None
    tax_parts: Optional[float] = None
    domicile: Optional[str] = None
    
    # Work filters
    seniority: Optional[str] = None
    contract_type: Optional[str] = None
    company_type: Optional[str] = None
    
    # Document filters
    has_rib: Optional[bool] = None  # has_iban
    has_qr_code: Optional[bool] = None  # qr_code
    
    # PDF filters
    identity_scan: Optional[bool] = None  # scan
    tax_pdf: Optional[bool] = None  # tax_info.pdf
    pay_pdf: Optional[bool] = None  # pay_pdf
    
    # Price filters
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    
    # Salary filters
    min_salary: Optional[float] = None
    
    # Pagination
    skip: int = Field(0, ge=0)
    limit: int = Field(100, ge=1, le=1000)
