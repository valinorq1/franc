# Guide des Filtres Avancés

Ce guide explique comment utiliser les filtres avancés sur la page `/cards`.

## Vue d'ensemble

Les filtres avancés permettent de rechercher des cartes selon plusieurs critères simultanément. Ils sont accessibles sur la page principale des cartes via un panneau déroulant "Recherche avancée".

## Filtres Disponibles

### 1. Filtres de Base

- **Type de document** : Filtrer par type de document d'identité (CNI FR, Passeport, etc.)
- **Pays** : Filtrer par pays d'origine
- **Statut** : Filtrer par statut (Disponible, Actif)
- **Civilité** : Filtrer par civilité (Homme, Femme)

### 2. Filtres Démographiques

- **Type de personne** : Filtrer par type ethnique (Black, Maghrébin)
  - Vous pouvez sélectionner plusieurs types
- **Année de naissance** : Filtrer par plage d'années de naissance
  - De : Année minimale
  - À : Année maximale

### 3. Filtres Fiscaux

- **Revenu imposable** : Filtrer par plage de revenus
  - De : Revenu minimum
  - À : Revenu maximum
- **Nombre de parts fiscales** : Filtrer par nombre exact de parts fiscales
- **Domiciliation** : Filtrer par code de domiciliation fiscale

### 4. Filtres Professionnels

- **Ancienneté du poste** : Filtrer par ancienneté
- **Type de contrat** : Filtrer par type de contrat de travail

### 5. Filtres de Documents

- **Présence de RIB sur FDP** : Cocher si RIB requis
- **Présence de QRCode sur FDP** : Cocher si QR Code requis
- **Filtrer par document PDF ou non** :
  - Document d'identité Scanné
  - Document d'imposition en PDF
  - Bulletins de salaire en PDF

## Comment Utiliser

### 1. Ouvrir le Panneau de Filtres

1. Accédez à la page `/cards`
2. Cliquez sur "Recherche avancée" en haut de la page
3. Le panneau de filtres s'ouvre

### 2. Sélectionner les Critères

1. Choisissez les critères de filtrage souhaités
2. Remplissez les champs nécessaires
3. Cochez les cases pour les options booléennes

### 3. Appliquer les Filtres

1. Cliquez sur le bouton **RECHERCHER**
2. Les résultats se filtrent instantanément
3. Seules les cartes correspondant à TOUS les critères sont affichées

### 4. Réinitialiser les Filtres

1. Cliquez sur le bouton **RÉINITIALISER**
2. Tous les champs sont effacés
3. Toutes les cartes sont à nouveau visibles

### 5. Sauvegarder une Recherche

1. Configurez vos filtres
2. Cliquez sur **Sauvegarder ma recherche**
3. (Fonctionnalité à venir)

## Exemples d'Utilisation

### Exemple 1 : Trouver des CNI françaises récentes
```
Type de document: CNI FR (Nouvelle)
Année de naissance: De 1985 À 2000
```

### Exemple 2 : Cartes avec QR Code et PDF
```
Présence de QRCode sur FDP: ✓
Bulletins de salaire en PDF: ✓
```

### Exemple 3 : Recherche par revenu
```
Revenu imposable: De 30000 À 50000
Nombre de parts fiscales: 2
```

## API Endpoint

Les filtres peuvent aussi être utilisés via l'API REST :

### POST `/api/v1/cards/filter`

**Body (JSON)** :
```json
{
  "document_type": "CNI FR (Nouvelle)",
  "country": "France",
  "birth_year_from": 1980,
  "birth_year_to": 2000,
  "status": "Disponible",
  "has_qr_code": true,
  "skip": 0,
  "limit": 100
}
```

**Response** : Liste des cartes correspondantes

## Filtres Client-Side vs Server-Side

**Actuellement** : Les filtres fonctionnent côté client (dans le navigateur)
- Rapide pour les petits ensembles de données
- Pas de requêtes réseau supplémentaires
- Limité aux cartes déjà chargées (100 par défaut)

**À venir** : Option pour filtrage côté serveur
- Pour les grandes bases de données
- Recherche dans toutes les cartes
- Pagination des résultats

## Notes Techniques

### Structure de Données

Les filtres utilisent les champs suivants de la table `cards` :

- **Identity** : `document_type`, `country`, `civility`, `birth_year`, `document_race`
- **Tax** : `tax_info.income`, `tax_info.parts`, `tax_info.domicile`, `tax_info.pdf`
- **Work** : `seniority`, `work_contract`
- **Documents** : `has_iban`, `qr_code`, `scan`, `pay_pdf`

### Performance

- Les filtres client-side sont optimisés pour ~1000 cartes
- Au-delà, considérez le filtrage serveur via l'API
- Les données de filtres (dropdowns) sont générées au chargement de la page

## Support

Pour toute question ou problème :
- Consultez les logs serveur
- Vérifiez la console JavaScript du navigateur
- Contactez l'équipe de développement
