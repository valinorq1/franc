"""
Import data from JSON directly to Card model (simplified structure)
"""
import json
import sys
from pathlib import Path
from app.database import SessionLocal
from app.models.card import Card
from datetime import datetime


def import_cards_from_json(json_file: str):
    """Import cards from JSON file"""
    db = SessionLocal()
    
    try:
        print("=" * 60)
        print(f"Import cards from {json_file}")
        print("=" * 60)
        
        # Load JSON file
        print("\n[INFO] Loading JSON file...")
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"[OK] Loaded {len(data)} records\n")
        
        # Import cards
        print(f"Importing {len(data)} cards...\n")
        
        imported = 0
        skipped = 0
        errors = 0
        
        for idx, item in enumerate(data, 1):
            pack_id = item.get('pack_id')
            
            print(f"[{idx}/{len(data)}] Processing card {pack_id}...")
            
            # Check if card already exists
            existing = db.query(Card).filter(Card.pack_id == pack_id).first()
            if existing:
                print(f"[SKIP] Card {pack_id} already exists")
                skipped += 1
                continue
            
            try:
                # Get first customer data
                customer = item.get('customers', [{}])[0] if item.get('customers') else {}
                
                # Prepare tax_info JSON
                tax_info = None
                tax_records = customer.get('tax', [])
                if tax_records:
                    tax = tax_records[0]
                    tax_info = {
                        "year": tax.get('annee_impots'),
                        "income": tax.get('revenu'),
                        "parts": tax.get('parts'),
                        "domicile": tax.get('domiciliation'),
                        "pdf": tax.get('pdf', False)
                    }
                
                # Prepare pay_records JSON
                pay_records = None
                pay_data = customer.get('pay', [])
                if pay_data:
                    pay_records = [
                        {
                            "year": pay.get('annee'),
                            "month": pay.get('mois'),
                            "amount": pay.get('salaire')
                        }
                        for pay in pay_data
                    ]
                
                # Get identity data
                identity_records = customer.get('identity', [])
                identity = identity_records[0] if identity_records else {}
                
                # Create card
                card = Card(
                    pack_id=pack_id,
                    status=item.get('statut', 'Unknown'),
                    price=item.get('price', 0.0),
                    comment=item.get('commentaire'),
                    
                    # Identity fields
                    document_type=identity.get('type_doc'),
                    quality=identity.get('qualite'),
                    black_and_white=identity.get('noiretblanc', False),
                    scan=identity.get('pdf', False),
                    birth_year=identity.get('birthdate'),
                    expiry_year=identity.get('expiry_date'),
                    document_race=identity.get('race'),
                    country=identity.get('country'),
                    borders_visible=identity.get('4_bords_visibles', False),
                    civility=identity.get('civilite'),
                    additional_document=identity.get('autre_doc', False),
                    
                    # JSON fields
                    tax_info=tax_info,
                    pay_records=pay_records,
                    
                    # Additional fields
                    pay_pdf=customer.get('pay_pdf', False),
                    qr_code=customer.get('qrcode_fdp', False),
                    bank_code=customer.get('code_banque'),
                    bank_name=None,
                    seniority=customer.get('anciennete'),
                    has_iban=customer.get('has_iban', False),
                    company_name=customer.get('nom_entreprise'),
                    work_contract=customer.get('contrat_travail'),
                    created_by=customer.get('created_by'),
                    
                    # Timestamps
                    created_at=datetime.fromisoformat(item['created_at'].replace('Z', '+00:00')) if item.get('created_at') else datetime.utcnow()
                )
                
                db.add(card)
                imported += 1
                print(f"[OK] Imported card: {pack_id}")
                
                # Commit every 10 cards for safety
                if imported % 10 == 0:
                    db.commit()
                    print(f"[INFO] Committed {imported} cards...")
                
            except Exception as e:
                print(f"[ERROR] Failed to import {pack_id}: {e}")
                errors += 1
                continue
        
        # Final commit
        db.commit()
        
        print("\n" + "=" * 60)
        print(f"[SUCCESS] Import completed!")
        print(f"  - Imported: {imported} cards")
        print(f"  - Skipped: {skipped} cards (already exist)")
        print(f"  - Errors: {errors} cards")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Import failed: {e}")
        db.rollback()
        return False
        
    finally:
        db.close()


def show_stats():
    """Show database statistics"""
    db = SessionLocal()
    
    try:
        print("\n" + "=" * 60)
        print("DATABASE STATISTICS")
        print("=" * 60)
        
        total = db.query(Card).count()
        print(f"Total cards: {total}")
        
        if total > 0:
            # Show sample
            sample = db.query(Card).first()
            print(f"\nSample card:")
            print(f"  pack_id: {sample.pack_id}")
            print(f"  status: {sample.status}")
            print(f"  price: {sample.price}€")
            print(f"  comment: {sample.comment}")
            print(f"  document_type: {sample.document_type}")
            print(f"  country: {sample.country}")
            print(f"  tax_info: {sample.tax_info}")
            print(f"  pay_records: {len(sample.pay_records) if sample.pay_records else 0} months")
        
        print("=" * 60)
        
    finally:
        db.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python import_cards.py <json_file>")
        print("Example: python import_cards.py example_10.json")
        sys.exit(1)
    
    json_file = sys.argv[1]
    
    if not Path(json_file).exists():
        print(f"[ERROR] File not found: {json_file}")
        sys.exit(1)
    
    success = import_cards_from_json(json_file)
    
    if success:
        show_stats()
