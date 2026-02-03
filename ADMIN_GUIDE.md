# 🔧 Guide de l'Administration

Guide d'utilisation de l'interface d'administration pour la gestion des cartes.

## 📍 Accès

- **Liste des cartes**: http://localhost:8001/admin
- **Créer une carte**: http://localhost:8001/admin/create
- **Éditer une carte**: http://localhost:8001/admin/edit/{id}

## 🎯 Fonctionnalités

### 1. Liste des cartes (`/admin`)

**Statistiques:**
- Total Cartes
- Disponibles
- Actifs

**Tableau:**
- ID, Pack ID, Statut, Prix, Pays, Date de création
- Actions: Éditer, Supprimer

**Actions:**
- `+ Nouvelle carte` - Créer une nouvelle carte
- `Éditer` - Modifier une carte existante
- `Supprimer` - Supprimer une carte (avec confirmation)

### 2. Formulaire de création/édition

#### Informations de base
- **Pack ID** * (requis)
- **Statut** * (requis): Disponible, Actif, Vendu
- **Prix** * (requis)
- **Commentaire**

#### Identité
- Civilité: Homme/Femme
- Type de document: CNI FR (Nouvelle), Passeport, etc.
- Année de naissance
- Année d'expiration
- Pays
- Qualité: HD, Moyenne, Basse
- Type
- **Checkboxes:**
  - Noir et Blanc
  - SCAN (décocher si c'est une photo)
  - 4 bords visibles
  - Document supplémentaire

#### Informations fiscales
- Année fiscale
- Revenu
- Parts (nombre décimal, ex: 1.5)
- Domiciliation (code postal)
- Document fiscal en PDF (checkbox)

#### Bulletin de paie
**Interface dynamique:**
- `+ Ajouter un mois` - Ajouter une nouvelle entrée
- Pour chaque entrée:
  - Année
  - Mois (dropdown avec noms français)
  - Montant (€)
  - Bouton ✕ pour supprimer

**Checkboxes:**
- Bulletin de paie en PDF
- QR Code présent

#### Informations complémentaires
- Code banque
- Nom de la banque
- Ancienneté
- Nom entreprise
- Contrat de travail
- IBAN disponible (checkbox)

## 💾 Sauvegarde des données

### Création
1. Remplir tous les champs requis (marqués *)
2. Ajouter les enregistrements de paie si nécessaire
3. Cliquer sur `Créer la carte`
4. Redirection automatique vers `/admin`

### Édition
1. Modifier les champs nécessaires
2. Les enregistrements de paie existants sont chargés automatiquement
3. Cliquer sur `Enregistrer les modifications`
4. Redirection automatique vers `/admin`

### Suppression
1. Cliquer sur `Supprimer`
2. Confirmer la suppression
3. La carte est supprimée définitivement

## 🔄 API Endpoints utilisés

### Web Routes
- `GET /admin` - Liste des cartes
- `GET /admin/create` - Formulaire de création
- `GET /admin/edit/{card_id}` - Formulaire d'édition
- `POST /admin/create` - Créer une carte
- `POST /admin/edit/{card_id}` - Mettre à jour une carte
- `POST /admin/delete/{card_id}` - Supprimer une carte

### CRUD Operations
```python
from app.crud import card

# Lire
card.get_card(db, card_id)
card.get_cards(db, skip=0, limit=100)

# Créer
card.create_card(db, card_data)

# Mettre à jour
card.update_card(db, card_id, card_update)

# Supprimer
card.delete_card(db, card_id)
```

## 📊 Format des données JSON

### Tax Info
```json
{
  "year": 2025,
  "income": 50000.00,
  "parts": 1.5,
  "domicile": 75,
  "pdf": true
}
```

### Pay Records
```json
[
  {
    "year": 2025,
    "month": "10",
    "amount": 3500.00
  },
  {
    "year": 2025,
    "month": "11",
    "amount": 3600.00
  }
]
```

## 🎨 Interface

- Design professionnel et épuré
- Responsive (mobile-friendly)
- Validation des champs
- Feedback visuel (hover, focus)
- Confirmation avant suppression

## ⚠️ Notes importantes

1. **Champs requis**: Pack ID, Statut, Prix sont obligatoires
2. **Pay Records**: Les enregistrements sans année, mois ou montant sont ignorés
3. **Suppression**: Irréversible, confirmation requise
4. **Navigation**: Bouton retour (←) pour revenir à la liste
5. **Validation**: Les données sont validées côté serveur via Pydantic

## 🔐 Sécurité

**Note**: Actuellement sans authentification. À implémenter avant la production:
- Système de login
- Gestion des rôles (admin, éditeur, lecteur)
- Protection CSRF
- Logs des modifications
