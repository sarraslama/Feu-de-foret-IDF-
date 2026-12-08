# Rapport qualité — généré par `run_pipeline.py`

Rapport déterministe : il ne change que si les données ou les règles changent.

Statuts : OK / ALERTE (on continue en le signalant) / TOLÉRÉ / BLOQUANT (arrêt).

| regle | source | dimension | selecteur | predicat | seuil | observe | statut |
|---|---|---|---|---|---|---|---|
| RQ1 | BDIFF | Complétude (champs requis) + cohérence | toutes les lignes | Année, Numéro, Département, INSEE, date non vides et date lisible ; 2 premiers caractères INSEE = département | 100 % (clés de jointure) | 0 ligne(s) incomplète(s), 0 incohérence(s) sur 347 | OK |
| RQ2 | Météo des forêts | Complétude (couverture) + validité | 8 départements IDF, tous les jours de publication | 1 ligne par département et par jour ; niveaux dans {1,2,3,4} | 100 % de la grille, 0 doublon | 2024: 960/960, 2025: 960/960, 2026: 1048/1048 ; 0 doublon(s) ; 0 niveau(x) hors échelle | OK |
| RQ3 | BDIFF | Unicité | toutes les lignes | (Année, Numéro) unique | 100 % d'unicité | 0 doublon(s) sur (Année, Numéro) ; 2 sur Numéro seul (non utilisé) | OK |
| RQ4 | BDIFF | Complétude (champs facultatifs) | Nature, Précision des surfaces, Décès/bâtiments, Précision de la donnée | taux de remplissage mesuré, aucun vide remplacé par 0 | aucun minimum (champs facultatifs) — mesuré à chaque exécution | nature 37.8% ; precision_surfaces 97.1% ; deces_ou_batiments_touches 30.5% ; precision_donnee 3.2% ; Type de peuplement 0 % | TOLÉRÉ |
| RQ5 | MOS | Complétude (géométrie) | Geo Shape, toutes les lignes | géométrie présente | ≤ 1% de vides (profil : 0,72 %) | 305 vide(s) / 42115 = 0.72% | OK |
| RQ6 | MOS | Cohérence (périmètre de l'extrait) | mos2025 / Poste 2025 | toutes les lignes = poste 1 « Bois ou forêts » (extrait filtré, D-009) | 100 % | 0 ligne(s) hors poste 1 sur 42115 | OK |
| RQ7 | BDIFF × artificialisation | Intégrité référentielle | codes INSEE des incendies IDF | code présent dans artif-commune (référentiel communal 2021) | 100 % | 0 code(s) absent(s) [] | OK |
| RQ8 | BDIFF, artificialisation | Validité (bornes) | surfaces et pourcentages | surfaces ≥ 0 ; pourcentages dans [0 ; 100] (flux négatifs autorisés) | 0 valeur hors borne | 0 surface(s) < 0 ; 0 % hors borne ; 176 flux négatif(s) conservé(s) | OK |
| RQ9 | BDIFF | Cohérence interne | lignes avec les deux surfaces | surface forêt ≤ surface parcourue | 0 ligne incohérente | 0 incohérence(s) sur 347 lignes contrôlables | OK |
| RQ10 | BDIFF × MDF | Recouvrement temporel | dates de validité J+1 vs dates d'alerte | au moins une saison commune | ≥ 1 saison | saisons communes : [2024, 2025] ; 39 incendie(s) dans les fenêtres MDF | OK |

## Manifeste des fichiers bruts

| fichier | present | octets | lignes_physiques | sha256 |
|---|---|---|---|---|
| Incendies.csv | True | 40967 | 351 | 1c7d261b0fdd1ae8e45b829fe7b9cf815fca39a979e115b47bb021732d5e7c1b |
| mdf_2024.csv | True | 451602 | 11521 | 53c1b0d89633afd3dbae17004affca64998654d77db7047e0abd607a8f2d6568 |
| mdf_2025.csv | True | 451602 | 11521 | 383c34692ed322c5ef14ef8b5c02c7b03d07c08a060eeeda2a98f0586313e15a |
| mdf_2026.csv | True | 481597 | 12577 | 5542af01679987c277edb49ccaf6651dc0b7dd6e1f76a91c152b1fd0a8dc05b3 |
| artif-commune.csv | True | 5866714 | 34932 | 334cce2312d0ea3f22d42ebfb5c61984566d4614a836d9f8f63ae074c10a7f3b |
| artif-departement.csv | True | 13307 | 101 | f535168241d0093c561fa61c3dea3098f17eacbe1134412b5b927a627010a240 |
| mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv | True | 66411014 | 42116 | 4c78f97cc5bb43fe38f7326f9490b52ac6c0aea1eb89ff818776c2ae478de95d |
