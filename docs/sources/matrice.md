# Matrice questions × sources

Questions : voir `docs/specification.md`, section 2 (Q1 à Q4). Degrés : complet / partiel / absent / inconnu, chaque degré justifié par une colonne ou une rubrique de fiche.

| Question | BDIFF | Météo des forêts | MOS | Artificialisation |
|---|---|---|---|---|
| **Q1** Zones les plus touchées en 77 et leurs caractéristiques | **complet** pour la localisation et l'ampleur : `Code INSEE`, `Surface parcourue (m2)`, `Surface forêt (m2)` ; **partiel** pour les caractéristiques : `Type de peuplement` vide à 100 % | **partiel** : `niveau_j1` à la maille département seulement | **partiel** : `insee`, `st_area_sh` donnent la surface boisée 2025, mais pas les autres classes (extrait forêts) | **partiel** : `pourcent_artif_2`, `commune_surface` décrivent la commune, pas la végétation |
| **Q2** Périodes et moments de la journée | **partiel** : `Date de première alerte` (date + heure, 100 % remplie) = proxy de l'heure de départ (D-011) | **partiel** : saisons juin–septembre seulement | absent | absent |
| **Q3** Faux positifs / faux négatifs du seuil MDF | **partiel** : feux recensés (type F) = proxy de « jour avec feu » ; `Date de première alerte`, `Département` | **partiel** : `niveau_j1`, `niveau_j2`, `num_dep`, `date` ; seules 2024–2025 recoupent la BDIFF | absent | absent |
| **Q4** Répartir budget et moyens | **partiel** : historique des feux (où, quand) | **partiel** : niveau de danger prévu | **partiel** : exposition boisée des communes | **partiel** : contexte territorial ; aucun budget, effectif ni coût dans aucune source |

## Lecture dans les deux sens

- **Question sans source complète** : Q2, Q3 et Q4 → décisions ci-dessous. Q1 est complète pour « où » mais partielle pour « quelles caractéristiques ».
- **Source sans question** : aucune. L'artificialisation sert surtout de référentiel communal (RQ7) et de contexte.

## Décisions (détail et coût dans `docs/journal-des-decisions.md`)

| Question | Ce qui manque | Décision | Journal |
|---|---|---|---|
| Q1 | Végétation / peuplement, relief | **Approximer** par la part boisée MOS 2025 et l'artificialisation | D-009, D-010 |
| Q2 | Heure réelle de départ | **Approximer** par l'heure de première alerte | D-011, D-012 |
| Q3 | Feux 2026, seuil officiel utilisé par le SDIS | **Approximer** sur 2024–2025 avec seuils N = 2, 3, 4 fixés d'avance ; **collecter** BDIFF 2026 | D-006, D-007, D-017 |
| Q4 | Budgets, effectifs, coûts, plannings | **Renoncer** à l'optimisation budgétaire ; **reformuler** en scénarios de ciblage ; **collecter** auprès du SDIS 77 | D-015 |

## Écarts avec la donnée idéale (analyse de la commande, section 4)

| Question | Meilleure source | Grain | Période | Fraîcheur | Emprise |
|---|---|---|---|---|---|
| Q1 | BDIFF + MOS | = (1 incendie / commune) | jusqu'en 2026 → 2006–2025 | = (consolidé 2025) | = (77, communes) |
| Q2 | BDIFF | 1 incendie avec heure de départ → heure de 1re alerte | = | = | = |
| Q3 | MDF × BDIFF | = (jour × département) | 5 saisons → 2 saisons (2024–2025) | = (quotidienne) | 77 + IDF = |
| Q4 | BDIFF (+ MDF, MOS) | moyens par secteur → aucun | = | = | = |
