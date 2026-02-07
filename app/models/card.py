from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime
from app.database import Base


class Card(Base):
    """Card model - simplified single table for all client data"""
    
    __tablename__ = "cards"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Pack information
    pack_id = Column(String(50), unique=True, index=True, nullable=False)
    status = Column(String(50), nullable=False)  # "Actif", "Disponible", etc.
    price = Column(Float, nullable=False)
    comment = Column(Text, nullable=True)
    
    # Identity information (flat fields for easy admin editing)
    document_type = Column(String(100), nullable=True)      # "CNI FR (Nouvelle)", "Passeport"
    quality = Column(String(50), nullable=True)             # "HD", "Moyenne"
    black_and_white = Column(Boolean, default=False)        # Noir et Blanc
    scan = Column(Boolean, default=False)                   # SCAN (was pdf in identity)
    birth_year = Column(Integer, nullable=True)             # Année de naissance
    expiry_year = Column(Integer, nullable=True)            # Année d'expiration
    document_race = Column(String(50), nullable=True)       # Type (was race)
    country = Column(String(100), nullable=True)            # Pays
    borders_visible = Column(Boolean, default=False)        # 4 bords visibles
    civility = Column(String(50), nullable=True)            # Civilité (Homme/Femme)
    additional_document = Column(Boolean, default=False)    # Document supplémentaire
    
    # Tax information (JSON for flexibility in admin)
    # Example: {"year": 2025, "income": 84564.00, "parts": 2, "domicile": 75, "pdf": true}
    tax_info = Column(JSON, nullable=True)
    
    # Pay records (JSON array for flexibility in admin)
    # Example: [
    #   {"year": 2025, "month": "10", "amount": 3575.00},
    #   {"year": 2025, "month": "11", "amount": 5082.00}
    # ]
    pay_records = Column(JSON, nullable=True)
    
    # Additional information
    pay_pdf = Column(Boolean, default=False)                # PDF bulletin de paie
    qr_code = Column(Boolean, default=False)                # QR Code
    bank_code = Column(String(50), nullable=True)           # Code banque
    bank_name = Column(String(255), nullable=True)          # Nom de la banque
    seniority = Column(String(50), nullable=True)           # Ancienneté
    has_iban = Column(Boolean, default=False)               # Has IBAN
    company_name = Column(String(255), nullable=True)       # Nom entreprise
    company_type = Column(String(100), nullable=True)       # Type de société (Fonctionnaire, +100 personne, -100 personne)
    work_contract = Column(String(255), nullable=True)      # Contrat de travail
    created_by = Column(String(255), nullable=True)         # Créé par
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Card(id={self.id}, pack_id='{self.pack_id}', status='{self.status}')>"
    
    @property
    def total_salary(self):
        """Calculate total salary from pay_records JSON"""
        if not self.pay_records:
            return 0.0
        return sum(record.get('amount', 0) for record in self.pay_records)
    
    @property
    def salary_summary(self):
        """Get formatted salary summary for display"""
        if not self.pay_records:
            return []
        
        # Sort by year and month
        sorted_records = sorted(
            self.pay_records,
            key=lambda x: (x.get('year', 0), x.get('month', '00'))
        )
        return sorted_records
