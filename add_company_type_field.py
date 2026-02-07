"""
Migration script to add company_type field to cards table
"""
from app.database import engine
from sqlalchemy import text

def add_company_type_field():
    """Add company_type column to cards table"""
    
    print("Adding company_type field to cards table...")
    
    with engine.connect() as conn:
        try:
            # Check if column already exists
            result = conn.execute(text("PRAGMA table_info(cards)"))
            columns = [row[1] for row in result]
            
            if 'company_type' in columns:
                print("Column company_type already exists. Skipping...")
                return
            
            # Add the column
            conn.execute(text(
                "ALTER TABLE cards ADD COLUMN company_type VARCHAR(100)"
            ))
            conn.commit()
            
            print("Successfully added company_type field!")
            
        except Exception as e:
            print(f"Error adding company_type field: {e}")
            conn.rollback()

if __name__ == "__main__":
    add_company_type_field()
