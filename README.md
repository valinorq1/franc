# French Data API

FastAPI проект для управления данными клиентов и пакетов.

## Структура проекта

```
french/
├── app/
│   ├── __init__.py
│   ├── main.py              # Главный файл приложения
│   ├── database.py          # Настройка БД и сессий
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py        # Конфигурация приложения
│   ├── models/              # SQLAlchemy модели
│   │   ├── __init__.py
│   │   ├── pack.py
│   │   ├── customer.py
│   │   ├── pay.py
│   │   ├── tax.py
│   │   └── identity.py
│   ├── schemas/             # Pydantic схемы
│   │   ├── __init__.py
│   │   ├── pack.py
│   │   ├── customer.py
│   │   ├── pay.py
│   │   ├── tax.py
│   │   └── identity.py
│   ├── crud/                # CRUD операции
│   │   ├── __init__.py
│   │   ├── pack.py
│   │   ├── customer.py
│   │   ├── pay.py
│   │   ├── tax.py
│   │   └── identity.py
│   └── api/                 # API endpoints
│       ├── __init__.py
│       └── v1/
│           ├── __init__.py
│           └── endpoints/
│               ├── __init__.py
│               ├── packs.py
│               └── customers.py
├── requirements.txt
├── .env.example
└── README.md
```

## Модели данных

### Pack (Пакет)
- **id**: Primary key
- **pack_id**: Уникальный идентификатор пакета (C0555, C0554, и т.д.)
- **statut**: Статус (Actif, Inactif)
- **price**: Цена пакета
- **commentaire**: Комментарий
- **created_at**, **updated_at**: Временные метки

### Customer (Клиент)
- **id**: Primary key
- **pack_id**: Foreign key к Pack
- **pay_pdf**, **has_iban**, **qrcode_fdp**: Boolean поля
- **code_banque**, **nom_entreprise**, **anciennete**, и др.
- Связи: pay_records, tax_records, identity_records

### Pay (Зарплата)
- **id**: Primary key
- **customer_id**: Foreign key к Customer
- **mois**: Месяц
- **annee**: Год
- **salaire**: Зарплата

### Tax (Налоги)
- **id**: Primary key
- **customer_id**: Foreign key к Customer
- **pdf**, **parts**, **revenu**, **situation**, **annee_impots**, и др.

### Identity (Документы)
- **id**: Primary key
- **customer_id**: Foreign key к Customer
- **type_doc**, **country**, **qualite**, **civilite**, **birthdate**, и др.

## Установка

1. Создайте виртуальное окружение:
```bash
python -m venv venv
```

2. Активируйте виртуальное окружение:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. База данных SQLite настроена автоматически:
   - По умолчанию используется `sqlite:///./french.db`
   - Файл `.env` уже создан с правильными настройками
   - Для PostgreSQL измените DATABASE_URL в `.env`

## Запуск

```bash
uvicorn app.main:app --reload
```

API будет доступен по адресу: http://localhost:8000

## API Документация

После запуска приложения, документация доступна по адресам:
- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## API Endpoints

### Packs
- `GET /api/v1/packs/` - Список пакетов
- `GET /api/v1/packs/count` - Количество пакетов
- `GET /api/v1/packs/{pack_id}` - Получить пакет по ID
- `GET /api/v1/packs/{pack_id}/with-customers` - Пакет с клиентами
- `GET /api/v1/packs/{pack_id}/full` - Пакет со всеми деталями
- `POST /api/v1/packs/` - Создать пакет
- `PATCH /api/v1/packs/{pack_id}` - Обновить пакет
- `DELETE /api/v1/packs/{pack_id}` - Удалить пакет

### Customers
- `GET /api/v1/customers/` - Список клиентов
- `GET /api/v1/customers/{customer_id}` - Получить клиента по ID
- `GET /api/v1/customers/{customer_id}/details` - Клиент со всеми деталями
- `POST /api/v1/customers/` - Создать клиента
- `PATCH /api/v1/customers/{customer_id}` - Обновить клиента
- `DELETE /api/v1/customers/{customer_id}` - Удалить клиента
- `POST /api/v1/customers/{customer_id}/pay` - Добавить записи зарплат
- `POST /api/v1/customers/{customer_id}/tax` - Добавить налоговые записи
- `POST /api/v1/customers/{customer_id}/identity` - Добавить документы

## Примеры использования

### Создание пакета
```bash
curl -X POST "http://localhost:8000/api/v1/packs/" \
  -H "Content-Type: application/json" \
  -d '{
    "pack_id": "C0555",
    "statut": "Actif",
    "price": 300.0,
    "commentaire": "Test pack"
  }'
```

### Получение пакета со всеми деталями
```bash
curl "http://localhost:8000/api/v1/packs/1/full"
```

## Разработка

Код написан модульно с четким разделением ответственности:
- **models/** - SQLAlchemy модели (БД)
- **schemas/** - Pydantic схемы (валидация)
- **crud/** - Функции для работы с БД
- **api/** - HTTP endpoints

Каждая функция имеет одну ответственность и легко тестируется.
