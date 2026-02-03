"""
Скрипт для инициализации базы данных
"""
from app.database import create_tables, drop_tables


def init_database(drop_existing: bool = False):
    """Инициализация базы данных"""
    
    if drop_existing:
        print("WARNING: Удаление существующих таблиц...")
        drop_tables()
        print("OK: Таблицы удалены")
    
    print("Создание таблиц...")
    create_tables()
    print("OK: Таблицы созданы успешно")
    
    print("\nСтруктура БД:")
    print("  - packs (Pack)")
    print("  - customers (Customer)")
    print("  - pay_records (Pay)")
    print("  - tax_records (Tax)")
    print("  - identity_records (Identity)")
    print("\nБаза данных готова к работе!")


if __name__ == "__main__":
    import sys
    
    drop = "--drop" in sys.argv
    
    if drop:
        confirm = input("WARNING: Вы уверены, что хотите удалить все таблицы? (yes/no): ")
        if confirm.lower() != "yes":
            print("Отменено")
            sys.exit(0)
    
    init_database(drop_existing=drop)
