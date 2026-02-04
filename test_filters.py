"""Test script for advanced filters"""
import requests
import json
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

BASE_URL = "http://localhost:8001"

def test_basic_filter():
    """Test basic filtering"""
    print("\n=== Testing basic filters ===")
    
    # Get all cards
    response = requests.get(f"{BASE_URL}/api/v1/cards")
    print(f"Total cards: {len(response.json())}")
    
    # Filter by status
    filters = {
        "status": "Disponible",
        "skip": 0,
        "limit": 100
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/cards/filter",
        json=filters
    )
    
    if response.status_code == 200:
        cards = response.json()
        print(f"[OK] Cards with status 'Disponible': {len(cards)}")
        if cards:
            print(f"  First card: {cards[0]['pack_id']}")
    else:
        print(f"[ERROR] Error: {response.status_code}")
        print(response.text)


def test_advanced_filters():
    """Test advanced filtering"""
    print("\n=== Testing advanced filters ===")
    
    # Test with birth year range
    filters = {
        "birth_year_from": 1980,
        "birth_year_to": 2000,
        "skip": 0,
        "limit": 100
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/cards/filter",
        json=filters
    )
    
    if response.status_code == 200:
        cards = response.json()
        print(f"✓ Cards with birth year 1980-2000: {len(cards)}")
        if cards:
            print(f"  Sample: {cards[0]['pack_id']} (birth_year: {cards[0].get('birth_year')})")
    else:
        print(f"[ERROR] Error: {response.status_code}")
        print(response.text)


def test_document_type_filter():
    """Test document type filter"""
    print("\n=== Testing document type filter ===")
    
    filters = {
        "document_type": "CNI FR (Nouvelle)",
        "skip": 0,
        "limit": 100
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/cards/filter",
        json=filters
    )
    
    if response.status_code == 200:
        cards = response.json()
        print(f"✓ Cards with 'CNI FR (Nouvelle)': {len(cards)}")
    else:
        print(f"[ERROR] Error: {response.status_code}")
        print(response.text)


def test_combined_filters():
    """Test combined filters"""
    print("\n=== Testing combined filters ===")
    
    filters = {
        "status": "Disponible",
        "birth_year_from": 1980,
        "birth_year_to": 2000,
        "has_qr_code": True,
        "skip": 0,
        "limit": 100
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/cards/filter",
        json=filters
    )
    
    if response.status_code == 200:
        cards = response.json()
        print(f"✓ Cards with combined filters: {len(cards)}")
    else:
        print(f"[ERROR] Error: {response.status_code}")
        print(response.text)


if __name__ == "__main__":
    print("Testing Advanced Filters API")
    print("=" * 50)
    
    try:
        test_basic_filter()
        test_advanced_filters()
        test_document_type_filter()
        test_combined_filters()
        
        print("\n" + "=" * 50)
        print("[OK] All tests completed!")
        
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Error: Cannot connect to server")
        print("  Make sure the server is running on http://localhost:8001")
    except Exception as e:
        print(f"\n[ERROR] Error: {e}")
