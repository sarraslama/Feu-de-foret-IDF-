# Données brutes — ne jamais modifier ces fichiers

Les fichiers ci-dessous sont conservés **tels que reçus**. Une nouvelle version s'ajoute (nouveau nom daté), elle ne remplace pas l'ancienne. `python run_pipeline.py` recalcule les empreintes à chaque exécution (`data/clean/manifeste_raw.csv`) : si une empreinte change, le fichier a été modifié.

| Fichier | Source | Reçu le | Lignes | SHA-256 | Dans Git |
|---|---|---|---|---|---|
| `Incendies.csv` | BDIFF (export IDF, type F, jusqu'au 31/12/2025) | 2026-11 (archive du cours) | 351 (3 lignes de métadonnées + en-tête + 347 feux) | `1c7d261b0fdd1ae8e45b829fe7b9cf815fca39a979e115b47bb021732d5e7c1b` | oui |
| `mdf_2024.csv` | Météo des forêts, saison 2024 | 2026-11 | 11 521 | `53c1b0d89633afd3dbae17004affca64998654d77db7047e0abd607a8f2d6568` | oui |
| `mdf_2025.csv` | Météo des forêts, saison 2025 | 2026-11 | 11 521 | `383c34692ed322c5ef14ef8b5c02c7b03d07c08a060eeeda2a98f0586313e15a` | oui |
| `mdf_2026.csv` | Météo des forêts, saison 2026 | 2026-11 | 12 577 | `5542af01679987c277edb49ccaf6651dc0b7dd6e1f76a91c152b1fd0a8dc05b3` | oui |
| `artif-commune.csv` | Artificialisation des sols, communes | 2026-11 | 34 932 | `334cce2312d0ea3f22d42ebfb5c61984566d4614a836d9f8f63ae074c10a7f3b` | oui |
| `artif-departement.csv` | Artificialisation des sols, départements | 2026-11 | 101 | `f535168241d0093c561fa61c3dea3098f17eacbe1134412b5b927a627010a240` | oui |
| `mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv` | MOS IDF (extrait forêts 2025) | 2026-11 | 42 116 | `4c78f97cc5bb43fe38f7326f9490b52ac6c0aea1eb89ff818776c2ae478de95d` | **non** (66 Mo, D-013) |

## Récupérer le MOS

Copier le fichier MOS (archive du cours / dossier partagé du groupe) dans ce dossier **sans le renommer**, puis vérifier :

```bash
sha256sum data/raw/mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv
# Windows PowerShell : Get-FileHash .\data\raw\mos-occupation-*.csv -Algorithm SHA256
```

Sans le MOS, le pipeline tourne quand même : les colonnes forêt de `dim_commune` et `dim_departement` sont absentes et la règle RQ5-6 passe en ALERTE.
