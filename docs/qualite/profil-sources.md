# Profil des sources — Île-de-France

Généré par `scripts/profil_sources.py` à partir des fichiers de `data/raw/`.

## BDIFF — `Incendies.csv`

Métadonnées d'export :

- `"Certaines données sont associées à l'ancienne version du formulaire incendie. Consultez la documentation pour plus d'informations."`
- `"Nombre d'incendies suivant les critères de sélection : 347"`
- `"Critères de sélection =>";"Date de première alerte, jusqu'à : 2025-12-31 23:59:00";"Région administrative : ILE-DE-FRANCE";"Type de feu : F"`

- Lignes : **347** ; `Numéro` distincts : 345 ; couples (Année, Numéro) distincts : 347
- Dates de première alerte : du 2006-07-26 15:05:00 au 2025-11-05 20:44:34
- Départements présents : {'77': 293, '91': 39, '95': 9, '78': 5, '94': 1} (absents du référentiel IDF : ['75', '92', '93'])
- Communes distinctes : 117

| Colonne | Remplies | Vides | Taux de remplissage |
|---|---|---|---|
| `Année` | 347 | 0 | 100.0% |
| `Numéro` | 347 | 0 | 100.0% |
| `Département` | 347 | 0 | 100.0% |
| `Code INSEE` | 347 | 0 | 100.0% |
| `Nom de la commune` | 347 | 0 | 100.0% |
| `Date de première alerte` | 347 | 0 | 100.0% |
| `Surface parcourue (m2)` | 347 | 0 | 100.0% |
| `Surface forêt (m2)` | 347 | 0 | 100.0% |
| `Surface maquis garrigues (m2)` | 0 | 347 | 0.0% |
| `Autres surfaces naturelles hors forêt (m2)` | 347 | 0 | 100.0% |
| `Surfaces agricoles (m2)` | 106 | 241 | 30.5% |
| `Autres surfaces (m2)` | 106 | 241 | 30.5% |
| `Surface autres terres boisées (m2)` | 241 | 106 | 69.5% |
| `Surfaces non boisées naturelles (m2)` | 241 | 106 | 69.5% |
| `Surfaces non boisées artificialisées (m2)` | 241 | 106 | 69.5% |
| `Surfaces non boisées (m2)` | 241 | 106 | 69.5% |
| `Précision des surfaces` | 337 | 10 | 97.1% |
| `Type de peuplement` | 0 | 347 | 0.0% |
| `Nature` | 131 | 216 | 37.8% |
| `Décès ou bâtiments touchés` | 106 | 241 | 30.5% |
| `Nombre de décès` | 48 | 299 | 13.8% |
| `Nombre de bâtiments totalement détruits` | 48 | 299 | 13.8% |
| `Nombre de bâtiments partiellement détruits` | 48 | 299 | 13.8% |
| `Précision de la donnée` | 11 | 336 | 3.2% |

## Météo des forêts — `mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv`

### 2024

- Séparateur `,` ; colonnes : `date`, `num_dep`, `niveau_j1`, `niveau_j2`, `nom_dep`
- National : 11520 lignes, 96 départements, 120 dates de publication
- IDF : 960 lignes ; du `2024-06-03T16:00:00Z` au `2024-09-30T16:00:00Z` ; doublons département × date : 0
- IDF `niveau_j1` : {'1': 958, '2': 2} ; `niveau_j2` : {'1': 959, '2': 1}
- Seine-et-Marne `niveau_j1` : {'1': 120}
- Valeurs vides (IDF) : 0

### 2025

- Séparateur `,` ; colonnes : `date`, `num_dep`, `niveau_j1`, `niveau_j2`, `dep_nom`
- National : 11520 lignes, 96 départements, 120 dates de publication
- IDF : 960 lignes ; du `2025-06-03T14:50:06Z` au `2025-09-30T14:50:03Z` ; doublons département × date : 0
- IDF `niveau_j1` : {'1': 837, '2': 120, '3': 3} ; `niveau_j2` : {'1': 841, '2': 116, '3': 3}
- Seine-et-Marne `niveau_j1` : {'1': 98, '2': 21, '3': 1}
- Valeurs vides (IDF) : 0

### 2026

- Séparateur `;` ; colonnes : `date`, `num_dep`, `niveau_j1`, `niveau_j2`, `nom_dep`
- National : 12576 lignes, 96 départements, 131 dates de publication
- IDF : 1048 lignes ; du `2026-05-28T14:50:07Z` au `2026-10-05T14:50:04Z` ; doublons département × date : 0
- IDF `niveau_j1` : {'1': 461, '2': 418, '3': 168, '4': 1} ; `niveau_j2` : {'1': 501, '2': 419, '3': 128}
- Seine-et-Marne `niveau_j1` : {'1': 42, '2': 62, '3': 27}
- Valeurs vides (IDF) : 0

## Artificialisation — `artif-commune.csv` (filtre IDF)

- Communes : **1267** ; par département : {'75': 1, '77': 507, '78': 259, '91': 194, '92': 36, '93': 40, '94': 47, '95': 183}
- Millésimes : {'75': '2018', '77': '2017', '78': '2018', '91': '2018', '92': '2018', '93': '2018', '94': '2018', '95': '2018'} → ['2021']
- Flux de surface négatifs : 176

| Colonne | Remplies | Vides | Taux de remplissage |
|---|---|---|---|
| `commune_code` | 1267 | 0 | 100.0% |
| `nom` | 1267 | 0 | 100.0% |
| `millesimes_1` | 1267 | 0 | 100.0% |
| `pourcent_artif_1` | 1267 | 0 | 100.0% |
| `surface_artif_1` | 1267 | 0 | 100.0% |
| `millesimes_2` | 1267 | 0 | 100.0% |
| `pourcent_artif_2` | 1267 | 0 | 100.0% |
| `surface_artif_2` | 1267 | 0 | 100.0% |
| `flux_surface_1_2` | 1267 | 0 | 100.0% |
| `flux_percent_1_2` | 1267 | 0 | 100.0% |
| `departement_code` | 1267 | 0 | 100.0% |
| `region_code` | 1267 | 0 | 100.0% |
| `epci_code` | 1267 | 0 | 100.0% |
| `scot_code` | 654 | 613 | 51.6% |
| `commune_surface` | 1267 | 0 | 100.0% |

## Artificialisation — `artif-departement.csv` (filtre IDF)

- Départements : 8 ; valeurs vides : 0

## MOS — `mos-occupation-du-sol-2025-and-2021-…csv`

- Polygones : **42115** ; codes INSEE distincts : 1204
- `Geo Shape` vides : 305
- `mos2025` : {'1': 42115} → l'extrait ne contient que les polygones « Bois ou forêts » en 2025
- `mos2021` (classe de ces mêmes polygones en 2021) : {'Bois ou forêts': 41830, 'Coupes ou clairières en forêts': 181, 'Espaces ouverts à végétation arbustive ou herbacée': 51, 'Chantiers': 15, 'Prairies': 11, 'Terres labourées': 7, 'Vergers, pépinières': 5, 'Surfaces engazonnées avec ou sans arbustes entretenus': 5, 'Extraction de matériaux': 3, "Entreposage à l'air libre": 1, 'Camping, caravaning': 1, "Jardins de l'habitat": 1, 'Eau fermée (étangs, lacs...)': 1, 'Parcs ou jardins publics': 1, 'Habitat individuel': 1, 'Cultures intensives sous serres': 1}
- Polygones par département : {'75': 164, '77': 20237, '78': 8962, '91': 7270, '92': 220, '93': 184, '94': 355, '95': 4723}
