# API Examples

## Packs

### Создать пакет
```bash
curl -X POST "http://localhost:8000/api/v1/packs/" \
  -H "Content-Type: application/json" \
  -d '{
    "pack_id": "C0555",
    "statut": "Actif",
    "price": 300.0,
    "commentaire": "tf 2025"
  }'
```

### Получить список пакетов
```bash
curl "http://localhost:8000/api/v1/packs/"
```

### Получить список пакетов с фильтром по статусу
```bash
curl "http://localhost:8000/api/v1/packs/?status=Actif"
```

### Получить пакет по ID
```bash
curl "http://localhost:8000/api/v1/packs/1"
```

### Получить пакет с клиентами
```bash
curl "http://localhost:8000/api/v1/packs/1/with-customers"
```

### Получить пакет со всеми деталями
```bash
curl "http://localhost:8000/api/v1/packs/1/full"
```

### Обновить пакет
```bash
curl -X PATCH "http://localhost:8000/api/v1/packs/1" \
  -H "Content-Type: application/json" \
  -d '{
    "statut": "Inactif"
  }'
```

### Удалить пакет
```bash
curl -X DELETE "http://localhost:8000/api/v1/packs/1"
```

## Customers

### Создать клиента
```bash
curl -X POST "http://localhost:8000/api/v1/customers/?pack_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "pack_id_str": "C0555",
    "pay_pdf": false,
    "has_iban": false,
    "qrcode_fdp": false,
    "created_by": "Docu Marchand"
  }'
```

### Получить список клиентов
```bash
curl "http://localhost:8000/api/v1/customers/"
```

### Получить клиента по ID
```bash
curl "http://localhost:8000/api/v1/customers/1"
```

### Получить клиента со всеми деталями
```bash
curl "http://localhost:8000/api/v1/customers/1/details"
```

### Добавить записи зарплат
```bash
curl -X POST "http://localhost:8000/api/v1/customers/1/pay" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "mois": "10",
      "annee": 2025,
      "salaire": 12021.0
    },
    {
      "mois": "11",
      "annee": 2025,
      "salaire": 12021.0
    },
    {
      "mois": "12",
      "annee": 2025,
      "salaire": 24287.0
    }
  ]'
```

### Добавить налоговые записи
```bash
curl -X POST "http://localhost:8000/api/v1/customers/1/tax" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "pdf": false,
      "parts": 4,
      "revenu": 196550.0,
      "autre_doc": false,
      "situation": "M",
      "annee_impots": 2025,
      "domiciliation": 45
    }
  ]'
```

### Добавить документы личности
```bash
curl -X POST "http://localhost:8000/api/v1/customers/1/identity" \
  -H "Content-Type: application/json" \
  -d '[
    {
      "pdf": true,
      "race": null,
      "country": "France",
      "qualite": "HD",
      "civilite": "Homme",
      "type_doc": "Passeport",
      "autre_doc": false,
      "birthdate": 1979,
      "expiry_date": 2027,
      "noiretblanc": false,
      "bords_visibles": true
    }
  ]'
```

### Обновить клиента
```bash
curl -X PATCH "http://localhost:8000/api/v1/customers/1" \
  -H "Content-Type: application/json" \
  -d '{
    "has_iban": true
  }'
```

### Удалить клиента
```bash
curl -X DELETE "http://localhost:8000/api/v1/customers/1"
```

## PowerShell Examples

Для PowerShell используйте `Invoke-RestMethod`:

### Создать пакет (PowerShell)
```powershell
$body = @{
    pack_id = "C0555"
    statut = "Actif"
    price = 300.0
    commentaire = "tf 2025"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/v1/packs/" -Method Post -Body $body -ContentType "application/json"
```

### Получить пакеты (PowerShell)
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/packs/" -Method Get
```

### Получить пакет со всеми деталями (PowerShell)
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/packs/1/full" -Method Get
```
