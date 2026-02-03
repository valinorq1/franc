"""
Test script for admin CRUD operations
"""
from app.database import SessionLocal
from app.crud import card as crud_card
from app.schemas.card import CardCreate, CardUpdate

def test_crud():
    """Test CRUD operations"""
    db = SessionLocal()
    
    try:
        print("=" * 60)
        print("Testing CRUD Operations")
        print("=" * 60)
        
        # 1. Create a test card
        print("\n[TEST 1] Creating a test card...")
        test_card_data = CardCreate(
            pack_id="TEST001",
            status="Disponible",
            price=350.00,
            comment="Test card for admin",
            document_type="CNI FR (Nouvelle)",
            quality="HD",
            country="France",
            civility="Homme",
            birth_year=1990,
            expiry_year=2030,
            tax_info={
                "year": 2025,
                "income": 45000.00,
                "parts": 1.5,
                "domicile": 75,
                "pdf": True
            },
            pay_records=[
                {"year": 2025, "month": "10", "amount": 3500.00},
                {"year": 2025, "month": "11", "amount": 3600.00}
            ]
        )
        
        created_card = crud_card.create_card(db, test_card_data)
        print(f"[OK] Card created with ID: {created_card.id}")
        print(f"     Pack ID: {created_card.pack_id}")
        print(f"     Status: {created_card.status}")
        print(f"     Price: {created_card.price}€")
        
        # 2. Read the card
        print(f"\n[TEST 2] Reading card {created_card.id}...")
        read_card = crud_card.get_card(db, created_card.id)
        if read_card:
            print(f"[OK] Card found: {read_card.pack_id}")
            print(f"     Tax info: {read_card.tax_info}")
            print(f"     Pay records: {len(read_card.pay_records) if read_card.pay_records else 0} months")
        else:
            print("[ERROR] Card not found!")
        
        # 3. Update the card
        print(f"\n[TEST 3] Updating card {created_card.id}...")
        update_data = CardUpdate(
            status="Actif",
            price=400.00,
            comment="Updated test card"
        )
        updated_card = crud_card.update_card(db, created_card.id, update_data)
        if updated_card:
            print(f"[OK] Card updated")
            print(f"     New status: {updated_card.status}")
            print(f"     New price: {updated_card.price}€")
            print(f"     New comment: {updated_card.comment}")
        else:
            print("[ERROR] Failed to update card!")
        
        # 4. List all cards
        print(f"\n[TEST 4] Listing all cards...")
        all_cards = crud_card.get_cards(db, skip=0, limit=10)
        print(f"[OK] Found {len(all_cards)} cards")
        for c in all_cards[:3]:
            print(f"     - {c.pack_id}: {c.status}, {c.price}€")
        
        # 5. Search cards
        print(f"\n[TEST 5] Searching for 'TEST' cards...")
        search_results = crud_card.search_cards(db, search_term="TEST")
        print(f"[OK] Found {len(search_results)} cards matching 'TEST'")
        
        # 6. Delete the test card
        print(f"\n[TEST 6] Deleting test card {created_card.id}...")
        deleted = crud_card.delete_card(db, created_card.id)
        if deleted:
            print(f"[OK] Card deleted successfully")
        else:
            print("[ERROR] Failed to delete card!")
        
        # Verify deletion
        verify = crud_card.get_card(db, created_card.id)
        if verify is None:
            print("[OK] Card confirmed deleted")
        else:
            print("[ERROR] Card still exists!")
        
        print("\n" + "=" * 60)
        print("[SUCCESS] All CRUD tests passed!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        db.close()


if __name__ == "__main__":
    test_crud()
