# 🔄 Migration Guide: Old Structure → New Card Model

## 📋 Overview

Упрощенная структура базы данных:
- **Было:** 5 таблиц (packs, customers, pay_records, tax_records, identity_records)
- **Стало:** 1 таблица (cards) с JSON полями

## ✨ Преимущества новой структуры

1. ✅ **Проще:** Одна таблица вместо 5
2. ✅ **Быстрее:** Меньше JOIN'ов
3. ✅ **Гибче:** JSON поля для pay_records и tax_info
4. ✅ **Удобнее для админки:** Легко добавлять/редактировать поля

## 🗄️ Новая структура

```sql
cards
├── id (PK)
├── pack_id (Unique)
├── status
├── price
├── comment
│
├── Identity fields (flat):
│   ├── document_type
│   ├── quality
│   ├── scan
│   ├── birth_year
│   ├── country
│   ├── civility
│   └── ...
│
├── tax_info (JSON):
│   └── {"year": 2025, "income": 84564, "parts": 2, "domicile": 75, "pdf": true}
│
├── pay_records (JSON):
│   └── [{"year": 2025, "month": "10", "amount": 3575}, ...]
│
└── Additional fields:
    ├── bank_code
    ├── seniority
    └── ...
```

## 🚀 Шаги миграции

### **Вариант 1: Миграция существующих данных**

```powershell
# 1. Создать новую таблицу cards
python init_db.py

# 2. Мигрировать данные из старой структуры
python migrate_to_cards.py

# 3. Проверить результат
python -c "from app.database import SessionLocal; from app.models import Card; db = SessionLocal(); print(f'Cards: {db.query(Card).count()}'); db.close()"

# 4. Перезапустить сервер
uvicorn app.main:app --reload --port 8001
```

### **Вариант 2: Чистая установка**

```powershell
# 1. Удалить старую БД
Remove-Item french.db -Force

# 2. Создать новую БД с таблицей cards
python -c "from app.database import create_tables; create_tables(); print('OK: Database created')"

# 3. Импортировать данные напрямую в cards
python import_cards.py example_10.json

# 4. Запустить сервер
uvicorn app.main:app --reload --port 8001
```

## 📊 Сравнение структур

### **Старая структура (5 таблиц):**

```python
# Получить данные - 4 JOIN'а
pack = db.query(Pack).options(
    joinedload(Pack.customers).joinedload(Customer.pay_records),
    joinedload(Pack.customers).joinedload(Customer.tax_records),
    joinedload(Pack.customers).joinedload(Customer.identity_records)
).filter(Pack.pack_id == "C0553").first()

# Доступ к данным
customer = pack.customers[0]
identity = customer.identity_records[0]
tax = customer.tax_records[0]
pays = customer.pay_records
```

### **Новая структура (1 таблица):**

```python
# Получить данные - БЕЗ JOIN'ов
card = db.query(Card).filter(Card.pack_id == "C0553").first()

# Доступ к данным
document_type = card.document_type
country = card.country
tax_info = card.tax_info  # {"year": 2025, "income": 64615, ...}
pay_records = card.pay_records  # [{"year": 2025, "month": "10", ...}, ...]
```

## 🔗 API Endpoints

### **Новые endpoints:**

```
GET    /api/v1/cards              - Все карточки
GET    /api/v1/cards/{id}         - Карточка по ID
GET    /api/v1/cards/pack/{pack_id} - Карточка по pack_id
POST   /api/v1/cards              - Создать карточку
PUT    /api/v1/cards/{id}         - Обновить карточку
DELETE /api/v1/cards/{id}         - Удалить карточку
GET    /api/v1/cards/count        - Количество карточек
GET    /api/v1/cards/stats        - Статистика
```

### **Веб интерфейс:**

```
GET /cards           - Список карточек
GET /cards/{id}      - Детали карточки
```

## 📝 Примеры работы с JSON полями

### **Tax Info:**

```python
# Создание
card = Card(
    pack_id="C0999",
    tax_info={
        "year": 2025,
        "income": 84564.00,
        "parts": 2,
        "domicile": 75,
        "pdf": True
    }
)

# Чтение
if card.tax_info:
    print(f"Income: {card.tax_info['income']}€")
    print(f"Parts: {card.tax_info['parts']}")

# Обновление
card.tax_info['income'] = 90000.00
db.commit()
```

### **Pay Records:**

```python
# Создание
card = Card(
    pack_id="C0999",
    pay_records=[
        {"year": 2025, "month": "10", "amount": 3575.00},
        {"year": 2025, "month": "11", "amount": 5082.00},
        {"year": 2025, "month": "12", "amount": 3575.00}
    ]
)

# Чтение
total_salary = sum(pay['amount'] for pay in card.pay_records)
print(f"Total: {total_salary}€")

# Добавление нового месяца
card.pay_records.append({"year": 2026, "month": "01", "amount": 4000.00})
db.commit()

# Использование свойства
for pay in card.salary_summary:  # Автоматически сортирует
    print(f"{pay['month']}/{pay['year']}: {pay['amount']}€")
```

## 🎯 Для админки

JSON поля идеально подходят для динамического редактирования:

```javascript
// Пример для админки
const card = {
  pack_id: "C0999",
  status: "Actif",
  price: 350,
  
  // Редактируемый JSON
  tax_info: {
    year: 2025,
    income: 84564,
    parts: 2,
    domicile: 75,
    pdf: true
  },
  
  // Массив записей о зарплате
  pay_records: [
    {year: 2025, month: "10", amount: 3575},
    {year: 2025, month: "11", amount: 5082}
  ]
};

// PUT /api/v1/cards/{id}
fetch(`/api/v1/cards/${cardId}`, {
  method: 'PUT',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify(card)
});
```

## ⚠️ Важно

1. **Старые endpoints** (`/api/v1/packs`, `/api/v1/customers`) продолжают работать
2. **Старые таблицы** НЕ удаляются автоматически
3. **Новые данные** импортируйте через `import_cards.py`
4. **JSON поля** требуют SQLite 3.9+ или PostgreSQL 9.2+

## 🔧 Удаление старых таблиц (опционально)

После успешной миграции можно удалить старые таблицы:

```python
from app.database import SessionLocal, engine
from app.models import Pack, Customer, Pay, Tax, Identity

db = SessionLocal()

# Удалить все данные
db.query(Identity).delete()
db.query(Tax).delete()
db.query(Pay).delete()
db.query(Customer).delete()
db.query(Pack).delete()
db.commit()

# Удалить таблицы из БД
Pack.__table__.drop(engine)
Customer.__table__.drop(engine)
Pay.__table__.drop(engine)
Tax.__table__.drop(engine)
Identity.__table__.drop(engine)
```

## ✅ Проверка работоспособности

```powershell
# 1. Проверить количество карточек
curl http://localhost:8001/api/v1/cards/count

# 2. Получить первую карточку
curl http://localhost:8001/api/v1/cards/1

# 3. Получить статистику
curl http://localhost:8001/api/v1/cards/stats

# 4. Открыть веб интерфейс
start http://localhost:8001/cards
```

## 📖 Документация

- **Swagger UI:** http://localhost:8001/docs
- **ReDoc:** http://localhost:8001/redoc
- **Веб интерфейс:** http://localhost:8001/cards

---

**Создано:** 2026-02-03  
**Версия:** 2.0  
**Структура:** Simplified (1 table with JSON)
