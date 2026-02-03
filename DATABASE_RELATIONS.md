# 🗄️ Связи в базе данных French Data API

## 📋 Оглавление
1. [Структура базы данных](#структура-базы-данных)
2. [Типы связей](#типы-связей)
3. [Детальное описание таблиц](#детальное-описание-таблиц)
4. [Как работают связи](#как-работают-связи)
5. [Foreign Keys (Внешние ключи)](#foreign-keys-внешние-ключи)
6. [Cascade Delete (Каскадное удаление)](#cascade-delete-каскадное-удаление)
7. [Примеры запросов](#примеры-запросов)
8. [Визуализация данных](#визуализация-данных)

---

## 🏗️ Структура базы данных

База данных состоит из **5 таблиц**, связанных между собой:

```
┌─────────────┐
│   packs     │  ← Главная таблица (корень)
└──────┬──────┘
       │
       │ 1:N (один ко многим)
       │
       ↓
┌─────────────┐
│  customers  │  ← Клиенты пакета
└──────┬──────┘
       │
       ├──────────────┬──────────────┬──────────────┐
       │              │              │              │
       │ 1:N          │ 1:N          │ 1:N          │
       │              │              │              │
       ↓              ↓              ↓              │
┌──────────┐   ┌──────────┐   ┌──────────┐        │
│pay_records│   │tax_records│  │identity_ │        │
│          │   │          │   │records   │        │
└──────────┘   └──────────┘   └──────────┘        │
                                                   │
Зарплаты       Налоги        Документы            │
клиента        клиента       личности             │
```

---

## 🔗 Типы связей

### **1:N (One-to-Many) - Один ко многим**

Это означает, что **одна запись** в родительской таблице может иметь **много записей** в дочерней таблице.

**Примеры в нашей БД:**
- 1 Pack → много Customers (один пакет содержит много клиентов)
- 1 Customer → много Pay records (один клиент имеет много записей о зарплате)
- 1 Customer → много Tax records (один клиент имеет много налоговых деклараций)
- 1 Customer → много Identity records (один клиент может иметь несколько документов)

---

## 📊 Детальное описание таблиц

### **Таблица 1: `packs`** (Корневая таблица)

**Назначение:** Хранит информацию о пакетах документов.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | Integer | **PRIMARY KEY** - уникальный идентификатор |
| `pack_id` | String(50) | Идентификатор пакета (например, "C0553") |
| `statut` | String(50) | Статус пакета ("Actif", "Disponible" и т.д.) |
| `price` | Float | Цена пакета |
| `commentaire` | Text | Комментарий к пакету |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата обновления |

**Связи:**
- `customers` → **1:N** с таблицей `customers`

---

### **Таблица 2: `customers`** (Клиенты)

**Назначение:** Хранит информацию о клиентах, привязанных к пакетам.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | Integer | **PRIMARY KEY** - уникальный идентификатор |
| `pack_id` | Integer | **FOREIGN KEY** → `packs.id` |
| `pack_id_str` | String(50) | Строковый ID пакета из JSON |
| `pay_pdf` | Boolean | Есть ли PDF зарплаты |
| `has_iban` | Boolean | Есть ли IBAN |
| `qrcode_fdp` | Boolean | Есть ли QR код |
| `code_banque` | String(50) | Код банка |
| `nom_entreprise` | String(255) | Название компании |
| `anciennete` | String(50) | Стаж работы |
| `contrat_travail` | String(255) | Тип контракта |
| `created_by` | String(255) | Кем создан |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата обновления |

**Связи:**
- `pack` → **N:1** с таблицей `packs` (принадлежит пакету)
- `pay_records` → **1:N** с таблицей `pay_records`
- `tax_records` → **1:N** с таблицей `tax_records`
- `identity_records` → **1:N** с таблицей `identity_records`

---

### **Таблица 3: `pay_records`** (Записи о зарплате)

**Назначение:** Хранит информацию о зарплатах клиента по месяцам.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | Integer | **PRIMARY KEY** - уникальный идентификатор |
| `customer_id` | Integer | **FOREIGN KEY** → `customers.id` |
| `mois` | String(10) | Месяц ("10", "11", "12") |
| `annee` | Integer | Год (2025, 2026) |
| `salaire` | Float | Сумма зарплаты |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата обновления |

**Связи:**
- `customer` → **N:1** с таблицей `customers` (принадлежит клиенту)

**Пример данных:**
```
customer_id: 12
mois: "11"
annee: 2025
salaire: 4797.00
```

---

### **Таблица 4: `tax_records`** (Налоговые записи)

**Назначение:** Хранит информацию о налоговых декларациях клиента.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | Integer | **PRIMARY KEY** - уникальный идентификатор |
| `customer_id` | Integer | **FOREIGN KEY** → `customers.id` |
| `pdf` | Boolean | Есть ли PDF |
| `parts` | Float | Количество частей (может быть 1.5, 2.25) |
| `revenu` | Float | Доход за год |
| `autre_doc` | Boolean | Есть ли другие документы |
| `situation` | String(10) | Семейное положение (M, C) |
| `annee_impots` | Integer | Год налогообложения |
| `domiciliation` | Integer | Домицилиация |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата обновления |

**Связи:**
- `customer` → **N:1** с таблицей `customers` (принадлежит клиенту)

**Пример данных:**
```
customer_id: 12
annee_impots: 2025
revenu: 64615.00
parts: 1.5
domiciliation: 1
```

---

### **Таблица 5: `identity_records`** (Документы личности)

**Назначение:** Хранит информацию о документах личности клиента.

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | Integer | **PRIMARY KEY** - уникальный идентификатор |
| `customer_id` | Integer | **FOREIGN KEY** → `customers.id` |
| `pdf` | Boolean | Есть ли PDF (SCAN) |
| `race` | String(50) | Тип документа |
| `country` | String(100) | Страна |
| `qualite` | String(50) | Качество ("Moyenne", "HD") |
| `civilite` | String(50) | Пол ("Homme", "Femme") |
| `type_doc` | String(100) | Тип документа ("Passeport") |
| `autre_doc` | Boolean | Есть ли другой документ |
| `birthdate` | Integer | Год рождения |
| `expiry_date` | Integer | Год истечения срока |
| `noiretblanc` | Boolean | Черно-белый |
| `bords_visibles` | Boolean | 4 границы видны |
| `created_at` | DateTime | Дата создания |
| `updated_at` | DateTime | Дата обновления |

**Связи:**
- `customer` → **N:1** с таблицей `customers` (принадлежит клиенту)

**Пример данных:**
```
customer_id: 12
type_doc: "Passeport"
qualite: "Moyenne"
pdf: True (SCAN = Oui)
birthdate: 1972
expiry_date: 2031
country: "France"
civilite: "Femme"
```

---

## 🔗 Как работают связи

### **Визуальный пример связей**

Давайте рассмотрим конкретный пример:

```
Pack C0553 (id=3)
├── price: 300.00
├── statut: "Actif"
├── commentaire: "tf 2025"
│
└── customers (1 клиент)
    │
    └── Customer (id=12)
        ├── pack_id: 3 ← СВЯЗЬ с Pack
        ├── code_banque: "10278"
        ├── anciennete: "N/A"
        │
        ├── pay_records (3 записи о зарплате)
        │   ├── Pay (id=100)
        │   │   ├── customer_id: 12 ← СВЯЗЬ с Customer
        │   │   ├── mois: "11"
        │   │   ├── annee: 2025
        │   │   └── salaire: 4797.00
        │   │
        │   ├── Pay (id=101)
        │   │   ├── customer_id: 12 ← СВЯЗЬ с Customer
        │   │   ├── mois: "12"
        │   │   ├── annee: 2025
        │   │   └── salaire: 4661.00
        │   │
        │   └── Pay (id=102)
        │       ├── customer_id: 12 ← СВЯЗЬ с Customer
        │       ├── mois: "10"
        │       ├── annee: 2025
        │       └── salaire: 4686.00
        │
        ├── tax_records (1 налоговая декларация)
        │   └── Tax (id=50)
        │       ├── customer_id: 12 ← СВЯЗЬ с Customer
        │       ├── annee_impots: 2025
        │       ├── revenu: 64615.00
        │       ├── parts: 1.5
        │       └── domiciliation: 1
        │
        └── identity_records (1 документ)
            └── Identity (id=60)
                ├── customer_id: 12 ← СВЯЗЬ с Customer
                ├── type_doc: "Passeport"
                ├── qualite: "Moyenne"
                ├── pdf: True
                ├── birthdate: 1972
                ├── expiry_date: 2031
                ├── country: "France"
                └── civilite: "Femme"
```

---

## 🔑 Foreign Keys (Внешние ключи)

**Foreign Key** - это поле в дочерней таблице, которое ссылается на **Primary Key** родительской таблицы.

### **Все Foreign Keys в нашей БД:**

```sql
-- Таблица customers
customer.pack_id → packs.id
  ↑ Это поле      ↑ Ссылается сюда

-- Таблица pay_records
pay.customer_id → customers.id

-- Таблица tax_records
tax.customer_id → customers.id

-- Таблица identity_records
identity.customer_id → customers.id
```

### **Как это работает в SQLAlchemy:**

```python
# В модели Customer
class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True)
    pack_id = Column(Integer, ForeignKey("packs.id", ondelete="CASCADE"))
    #                          ↑ Это Foreign Key, который ссылается на packs.id
    
    # Relationship - для удобного доступа к связанным данным
    pack = relationship("Pack", back_populates="customers")
    #      ↑ Теперь можно делать customer.pack для получения родительского пакета
```

---

## 💥 Cascade Delete (Каскадное удаление)

**Что это?** Когда удаляется родительская запись, автоматически удаляются все дочерние записи.

### **Пример:**

```python
# Удаляем Pack с id=3
db.query(Pack).filter(Pack.id == 3).delete()
db.commit()

# Что произойдет:
# 1. Удалится Pack (id=3)
# 2. Удалятся все Customers с pack_id=3
# 3. Удалятся все Pay records этих клиентов
# 4. Удалятся все Tax records этих клиентов
# 5. Удалятся все Identity records этих клиентов
```

### **Как это настроено:**

```python
# В модели Pack
class Pack(Base):
    customers = relationship(
        "Customer", 
        back_populates="pack", 
        cascade="all, delete-orphan"
        #       ↑ При удалении Pack удалятся все его Customers
    )

# В модели Customer
class Customer(Base):
    pack_id = Column(Integer, ForeignKey("packs.id", ondelete="CASCADE"))
    #                                                  ↑ На уровне БД
    
    pay_records = relationship(
        "Pay", 
        back_populates="customer", 
        cascade="all, delete-orphan"
        #       ↑ При удалении Customer удалятся все его Pay records
    )
```

### **Цепочка каскадного удаления:**

```
Удаляем Pack
    ↓ CASCADE
Удаляются все Customers этого Pack
    ↓ CASCADE
Удаляются все Pay/Tax/Identity records этих Customers
```

---

## 📝 Примеры запросов

### **1. Получить Pack со всеми связанными данными**

```python
from sqlalchemy.orm import joinedload
from app.models import Pack, Customer

# Eager loading - загружаем все связанные данные сразу
pack = db.query(Pack).options(
    joinedload(Pack.customers).joinedload(Customer.pay_records),
    joinedload(Pack.customers).joinedload(Customer.tax_records),
    joinedload(Pack.customers).joinedload(Customer.identity_records)
).filter(Pack.pack_id == "C0553").first()

# Теперь можно обращаться без дополнительных запросов:
print(pack.pack_id)  # "C0553"
print(pack.customers[0].code_banque)  # "10278"
print(pack.customers[0].pay_records[0].salaire)  # 4797.00
print(pack.customers[0].tax_records[0].revenu)  # 64615.00
print(pack.customers[0].identity_records[0].type_doc)  # "Passeport"
```

### **2. Получить все зарплаты клиента**

```python
customer = db.query(Customer).filter(Customer.id == 12).first()

# Благодаря relationship можем просто обратиться к pay_records
for pay in customer.pay_records:
    print(f"{pay.mois}/{pay.annee}: {pay.salaire}€")
# Вывод:
# 11/2025: 4797.00€
# 12/2025: 4661.00€
# 10/2025: 4686.00€
```

### **3. Получить Pack из Customer**

```python
customer = db.query(Customer).filter(Customer.id == 12).first()

# Благодаря relationship можем обратиться к родительскому Pack
pack = customer.pack
print(f"Pack ID: {pack.pack_id}, Price: {pack.price}€")
# Вывод: Pack ID: C0553, Price: 300.00€
```

### **4. Создать новую запись со связями**

```python
# Создаем Pack
new_pack = Pack(
    pack_id="C0999",
    statut="Actif",
    price=350.00,
    commentaire="Nouveau pack"
)
db.add(new_pack)
db.flush()  # Получаем new_pack.id

# Создаем Customer, привязанный к Pack
new_customer = Customer(
    pack_id=new_pack.id,  # ← СВЯЗЬ
    code_banque="12345"
)
db.add(new_customer)
db.flush()  # Получаем new_customer.id

# Создаем Pay record, привязанный к Customer
new_pay = Pay(
    customer_id=new_customer.id,  # ← СВЯЗЬ
    mois="01",
    annee=2026,
    salaire=5000.00
)
db.add(new_pay)

db.commit()  # Сохраняем все в БД
```

### **5. Удалить Pack (каскадное удаление)**

```python
# Находим Pack
pack = db.query(Pack).filter(Pack.pack_id == "C0553").first()

# Удаляем
db.delete(pack)
db.commit()

# Автоматически удалятся:
# - Все Customers этого Pack
# - Все Pay records этих Customers
# - Все Tax records этих Customers
# - Все Identity records этих Customers
```

---

## 📈 Визуализация данных

### **Полная схема БД с примером данных:**

```
┌──────────────────────────────────────────────┐
│ packs (id=3)                                 │
├──────────────────────────────────────────────┤
│ pack_id: "C0553"                             │
│ statut: "Actif"                              │
│ price: 300.00                                │
│ commentaire: "tf 2025"                       │
│ created_at: 2026-02-02 17:04:24             │
└────────────────┬─────────────────────────────┘
                 │
                 │ customers (1:N)
                 │
                 ↓
┌──────────────────────────────────────────────┐
│ customers (id=12)                            │
├──────────────────────────────────────────────┤
│ pack_id: 3 ← FK                             │
│ code_banque: "10278"                         │
│ anciennete: "N/A"                            │
│ pay_pdf: False                               │
└────────┬──────┬──────┬──────────────────────┘
         │      │      │
         │      │      └─── identity_records (1:N)
         │      │           ↓
         │      │      ┌─────────────────────────┐
         │      │      │ identity_records (id=60)│
         │      │      ├─────────────────────────┤
         │      │      │ customer_id: 12 ← FK   │
         │      │      │ type_doc: "Passeport"  │
         │      │      │ qualite: "Moyenne"     │
         │      │      │ pdf: True (SCAN)       │
         │      │      │ birthdate: 1972        │
         │      │      │ expiry_date: 2031      │
         │      │      │ country: "France"      │
         │      │      │ civilite: "Femme"      │
         │      │      └─────────────────────────┘
         │      │
         │      └─── tax_records (1:N)
         │           ↓
         │      ┌─────────────────────────┐
         │      │ tax_records (id=50)     │
         │      ├─────────────────────────┤
         │      │ customer_id: 12 ← FK   │
         │      │ annee_impots: 2025     │
         │      │ revenu: 64615.00       │
         │      │ parts: 1.5             │
         │      │ domiciliation: 1       │
         │      │ pdf: False             │
         │      └─────────────────────────┘
         │
         └─── pay_records (1:N)
              ↓
         ┌─────────────────────────┐
         │ pay_records (id=100)    │
         ├─────────────────────────┤
         │ customer_id: 12 ← FK   │
         │ mois: "11"             │
         │ annee: 2025            │
         │ salaire: 4797.00       │
         └─────────────────────────┘
         
         ┌─────────────────────────┐
         │ pay_records (id=101)    │
         ├─────────────────────────┤
         │ customer_id: 12 ← FK   │
         │ mois: "12"             │
         │ annee: 2025            │
         │ salaire: 4661.00       │
         └─────────────────────────┘
         
         ┌─────────────────────────┐
         │ pay_records (id=102)    │
         ├─────────────────────────┤
         │ customer_id: 12 ← FK   │
         │ mois: "10"             │
         │ annee: 2025            │
         │ salaire: 4686.00       │
         └─────────────────────────┘
```

---

## 🎯 Ключевые концепции

### **1. Primary Key (PK)**
- Уникальный идентификатор записи
- Обычно называется `id`
- Автоинкрементный Integer

### **2. Foreign Key (FK)**
- Поле, которое ссылается на Primary Key другой таблицы
- Создает связь между таблицами
- Пример: `customer.pack_id` → `packs.id`

### **3. Relationship**
- SQLAlchemy механизм для удобного доступа к связанным данным
- Не создает столбец в БД, только в Python коде
- Позволяет писать: `pack.customers` вместо ручных JOIN запросов

### **4. Cascade**
- Автоматическое удаление/обновление связанных записей
- `cascade="all, delete-orphan"` - удалять дочерние записи при удалении родительской
- `ondelete="CASCADE"` - на уровне базы данных

### **5. Back Populates**
- Двусторонняя связь между моделями
- Пример: `Pack.customers` ↔ `Customer.pack`
- Позволяет идти от родителя к детям и обратно

---

## 🔍 Как проверить связи

### **В коде Python:**

```python
# Проверить связь Pack → Customer
pack = db.query(Pack).first()
print(f"Pack имеет {len(pack.customers)} клиентов")

# Проверить связь Customer → Pack
customer = db.query(Customer).first()
print(f"Клиент принадлежит пакету {customer.pack.pack_id}")

# Проверить связь Customer → Pay
customer = db.query(Customer).first()
print(f"У клиента {len(customer.pay_records)} записей о зарплате")
```

### **Прямым SQL запросом:**

```sql
-- Получить Pack со всеми данными
SELECT 
    p.pack_id,
    c.id as customer_id,
    pay.salaire,
    tax.revenu,
    i.type_doc
FROM packs p
LEFT JOIN customers c ON c.pack_id = p.id
LEFT JOIN pay_records pay ON pay.customer_id = c.id
LEFT JOIN tax_records tax ON tax.customer_id = c.id
LEFT JOIN identity_records i ON i.customer_id = c.id
WHERE p.pack_id = 'C0553';
```

---

## 📚 Итоги

**Иерархия связей:**
```
Pack (корень)
  → Customers (1:N)
      → Pay Records (1:N)
      → Tax Records (1:N)
      → Identity Records (1:N)
```

**Что нужно запомнить:**
1. ✅ **Foreign Key** создает связь между таблицами
2. ✅ **Relationship** делает работу с этими связями удобной
3. ✅ **Cascade** автоматически удаляет связанные записи
4. ✅ **1:N** означает "один родитель, много детей"
5. ✅ Все связи идут через **ID** (Primary Key → Foreign Key)

**Полный путь данных:**
```
JSON → import_data.py → БД (с FK связями) → SQLAlchemy (relationships) → FastAPI → Jinja2 → HTML
```

---

## 🆘 Полезные команды

```python
# Проверить структуру БД
python -c "from app.database import engine; from app.models import Base; print(Base.metadata.tables.keys())"

# Проверить данные в конкретной таблице
python -c "from app.database import SessionLocal; from app.models import Pack; db = SessionLocal(); print(db.query(Pack).count()); db.close()"

# Проверить связи конкретного Pack
python -c "from app.database import SessionLocal; from app.models import Pack; db = SessionLocal(); p = db.query(Pack).first(); print(f'Customers: {len(p.customers)}'); print(f'Pay records: {sum(len(c.pay_records) for c in p.customers)}'); db.close()"
```

---

**Создано:** 2026-02-03  
**Версия:** 1.0  
**База данных:** SQLite + SQLAlchemy  
