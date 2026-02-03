# Архитектура проекта

## Принципы

Проект построен на основе следующих принципов:

1. **Модульность** - каждый модуль имеет четкую ответственность
2. **Разделение слоев** - БД, бизнес-логика и API разделены
3. **Малые функции** - функции выполняют одну задачу
4. **Переиспользование** - общая логика вынесена в отдельные функции

## Структура слоев

```
┌─────────────────────────────────────────┐
│           API Layer (FastAPI)           │
│     app/api/v1/endpoints/*.py           │
│  - HTTP endpoints                       │
│  - Request/Response validation          │
│  - HTTP status codes                    │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│         Business Logic (CRUD)           │
│         app/crud/*.py                   │
│  - Database operations                  │
│  - Business rules                       │
│  - Data transformations                 │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│      Data Layer (SQLAlchemy)            │
│         app/models/*.py                 │
│  - Database tables                      │
│  - Relationships                        │
│  - Constraints                          │
└─────────────────────────────────────────┘
```

## Слои приложения

### 1. Models (app/models/)
**Ответственность:** Определение структуры БД

- `pack.py` - Таблица пакетов
- `customer.py` - Таблица клиентов
- `pay.py` - Таблица зарплат
- `tax.py` - Таблица налогов
- `identity.py` - Таблица документов

**Функции каждой модели:**
- Определение колонок
- Определение связей (relationships)
- `__repr__` для отладки

### 2. Schemas (app/schemas/)
**Ответственность:** Валидация данных

Каждая схема имеет 3-4 класса:
- `Base` - общие поля
- `Create` - для создания
- `Update` - для обновления
- `InDB` - для чтения из БД

**Пример структуры:**
```python
PayBase          # Общие поля
  ├── PayCreate  # Наследует Base
  └── PayUpdate  # Наследует Base

PayInDB          # Добавляет id, timestamps
```

### 3. CRUD (app/crud/)
**Ответственность:** Операции с БД

Каждый CRUD модуль содержит малые функции:

**Чтение:**
- `get_X_by_id()` - получить по ID
- `get_Xs()` - получить список с пагинацией
- `get_Xs_by_Y()` - получить с фильтром

**Создание:**
- `create_X()` - создать один
- `create_Xs_bulk()` - создать несколько

**Обновление:**
- `update_X()` - обновить по ID

**Удаление:**
- `delete_X()` - удалить один
- `delete_Xs_by_Y()` - удалить несколько

### 4. API Endpoints (app/api/v1/endpoints/)
**Ответственность:** HTTP интерфейс

Каждый endpoint:
1. Валидирует вход (Pydantic)
2. Вызывает CRUD функции
3. Обрабатывает ошибки
4. Возвращает ответ

**Структура endpoint:**
```python
@router.get("/{id}")
def get_item(id: int, db: Session = Depends(get_db)):
    # 1. Получить из БД
    item = crud.get_by_id(db, id)
    
    # 2. Проверить существование
    if not item:
        raise HTTPException(404, "Not found")
    
    # 3. Вернуть результат
    return item
```

## Связи между таблицами

```
Pack (1) ──────────< (N) Customer
                          │
                          ├──────< (N) Pay
                          ├──────< (N) Tax
                          └──────< (N) Identity
```

**Cascade delete:** При удалении Pack удаляются все связанные записи

## Примеры модульности

### Пример 1: Создание клиента с деталями

**Плохо (монолитная функция):**
```python
def create_customer_with_all_data(db, pack_id, customer_data):
    # 100+ строк кода
    # Создание клиента
    # Создание зарплат
    # Создание налогов
    # Создание документов
    pass
```

**Хорошо (модульный подход):**
```python
# 1. Создать клиента
customer = crud_customer.create_customer(db, customer_data, pack_id)

# 2. Добавить зарплаты
crud_pay.create_pays_bulk(db, pays, customer.id)

# 3. Добавить налоги
crud_tax.create_taxes_bulk(db, taxes, customer.id)

# 4. Добавить документы
crud_identity.create_identities_bulk(db, identities, customer.id)
```

### Пример 2: Получение данных

**Плохо:**
```python
def get_everything():
    # Получить все в одной функции
    pass
```

**Хорошо:**
```python
# Разные уровни детализации
crud_pack.get_pack_by_id()           # Только пакет
crud_pack.get_pack_with_customers()   # + клиенты
crud_pack.get_pack_full_details()     # + все детали
```

## Конфигурация

Вся конфигурация в `app/core/config.py`:
- Настройки БД
- API параметры
- Переменные окружения

**Использование:**
```python
from app.core.config import settings

database_url = settings.DATABASE_URL
```

## Dependency Injection

FastAPI использует DI для передачи зависимостей:

```python
def endpoint(db: Session = Depends(get_db)):
    # db автоматически создается и закрывается
    pass
```

## Обработка ошибок

**Стандартный подход:**
```python
item = crud.get_by_id(db, id)
if not item:
    raise HTTPException(404, "Not found")
```

**Все ошибки возвращают JSON:**
```json
{
  "detail": "Not found"
}
```

## Миграции БД

Для миграций используется Alembic (опционально):

```bash
# Создать миграцию
alembic revision --autogenerate -m "Add new field"

# Применить миграции
alembic upgrade head
```

## Тестирование

Структура позволяет легко тестировать каждый слой:

```python
# Тест CRUD
def test_create_pack():
    pack = crud_pack.create_pack(db, pack_data)
    assert pack.id is not None

# Тест API
def test_create_pack_endpoint():
    response = client.post("/api/v1/packs/", json=pack_data)
    assert response.status_code == 201
```

## Масштабирование

Для масштабирования можно:
1. Добавить новые endpoints в `app/api/v1/endpoints/`
2. Создать новые CRUD функции в `app/crud/`
3. Добавить новые модели в `app/models/`

Каждый модуль независим и легко расширяется.
