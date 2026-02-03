# 🚀 Быстрый старт

## 1. Установка зависимостей

```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать
venv\Scripts\activate

# Установить пакеты
pip install -r requirements.txt
```

## 2. Настройка базы данных

### По умолчанию используется SQLite

База данных SQLite будет создана автоматически в файле `french.db`.

**Ничего настраивать не нужно!** Проект готов к работе из коробки.

### (Опционально) Переключение на PostgreSQL

Если нужна PostgreSQL, создайте `.env` файл:
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/french_db
```

## 3. Инициализация БД

```bash
python init_db.py
```

Или с очисткой существующих данных:
```bash
python init_db.py --drop
```

## 4. Импорт данных (опционально)

```bash
# Импорт из example_100.json
python import_data.py

# Или из другого файла
python import_data.py example.json
```

## 5. Запуск сервера

```bash
uvicorn app.main:app --reload
```

Сервер запустится на http://localhost:8000

## 6. Проверка работы

### Откройте документацию API:
- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

### Проверьте health endpoint:
```bash
curl http://localhost:8000/health
```

### Создайте первый пакет:
```bash
curl -X POST "http://localhost:8000/api/v1/packs/" \
  -H "Content-Type: application/json" \
  -d '{
    "pack_id": "C0001",
    "statut": "Actif",
    "price": 300.0,
    "commentaire": "Test pack"
  }'
```

### Получите список пакетов:
```bash
curl http://localhost:8000/api/v1/packs/
```

## PowerShell версия

Для Windows PowerShell используйте:

```powershell
# Проверка health
Invoke-RestMethod -Uri "http://localhost:8000/health"

# Создание пакета
$body = @{
    pack_id = "C0001"
    statut = "Actif"
    price = 300.0
    commentaire = "Test pack"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/v1/packs/" -Method Post -Body $body -ContentType "application/json"

# Получение пакетов
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/packs/"
```

## Структура проекта

```
french/
├── app/
│   ├── main.py              # Главный файл приложения
│   ├── database.py          # Настройка БД
│   ├── core/
│   │   └── config.py        # Конфигурация
│   ├── models/              # SQLAlchemy модели (БД)
│   ├── schemas/             # Pydantic схемы (валидация)
│   ├── crud/                # CRUD операции
│   └── api/                 # HTTP endpoints
├── requirements.txt         # Зависимости
├── init_db.py              # Инициализация БД
├── import_data.py          # Импорт из JSON
├── README.md               # Полная документация
├── ARCHITECTURE.md         # Описание архитектуры
└── api_examples.md         # Примеры API запросов
```

## Основные endpoints

### Packs
- `GET /api/v1/packs/` - Список пакетов
- `POST /api/v1/packs/` - Создать пакет
- `GET /api/v1/packs/{id}` - Получить пакет
- `GET /api/v1/packs/{id}/full` - Пакет со всеми деталями
- `PATCH /api/v1/packs/{id}` - Обновить пакет
- `DELETE /api/v1/packs/{id}` - Удалить пакет

### Customers
- `GET /api/v1/customers/` - Список клиентов
- `POST /api/v1/customers/` - Создать клиента
- `GET /api/v1/customers/{id}/details` - Клиент с деталями
- `POST /api/v1/customers/{id}/pay` - Добавить зарплаты
- `POST /api/v1/customers/{id}/tax` - Добавить налоги
- `POST /api/v1/customers/{id}/identity` - Добавить документы

## Troubleshooting

### Проблема: "Module not found"
```bash
# Убедитесь что venv активирован
venv\Scripts\activate

# Переустановите зависимости
pip install -r requirements.txt
```

### Проблема: "Database connection failed"
- Проверьте DATABASE_URL в .env
- Убедитесь что PostgreSQL запущен
- Проверьте права доступа к БД

### Проблема: "Port 8000 already in use"
```bash
# Используйте другой порт
uvicorn app.main:app --port 8001
```

## Следующие шаги

1. Изучите [README.md](README.md) для полной документации
2. Посмотрите [ARCHITECTURE.md](ARCHITECTURE.md) для понимания структуры
3. Используйте [api_examples.md](api_examples.md) для примеров запросов
4. Откройте Swagger UI для интерактивного тестирования

## Полезные команды

```bash
# Запуск с автоперезагрузкой
uvicorn app.main:app --reload

# Запуск на определенном порту
uvicorn app.main:app --port 8001

# Запуск для доступа извне
uvicorn app.main:app --host 0.0.0.0

# Инициализация БД
python init_db.py

# Импорт данных
python import_data.py example_100.json
```
