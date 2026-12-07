# Fiche source — Météo des forêts (Météo-France)

Fichiers reçus : `data/raw/mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv` · Questions : Q3 (contexte Q2, Q4)

| Rubrique | Valeur |
|---|---|
| Propriétaire et système | Météo-France, dispositif « Météo des forêts » (jeu « Archives de la Météo des forêts » sur data.gouv.fr ; une API existe aussi). |
| Mode d'accès et format | Téléchargement CSV d'archives. Séparateur `,` (2024, 2025) ou `;` (2026). |
| Grain (une ligne = ?) | **Un département × un bulletin quotidien**, avec deux prévisions : `niveau_j1` (lendemain) et `niveau_j2` (surlendemain). |
| Emprise géographique | France métropolitaine, 96 départements ; filtre IDF = 8 départements. |
| Période réellement couverte | 2024 : bulletins du 03/06 au 30/09 (120 jours). 2025 : 03/06 au 30/09 (120). 2026 : 28/05 au 05/10 (131). |
| Date de dernière mise à jour affichée | Page data.gouv.fr consultée le 2026-12-07 : mise à jour du 5 août 2026 (à revérifier pour l'archive 2026 complète). |
| Fréquence de mise à jour | Quotidienne pendant la saison (bulletin vers 17 h). |
| Volumétrie | 11 520 + 11 520 + 12 576 lignes (national) ; IDF : 960 + 960 + 1 048. |
| Clés disponibles | `num_dep` (département) + `date` (jour de publication → jour de validité J+1 / J+2). |
| Données personnelles | Aucune. |
| Licence | **Non vérifiée** (Licence Ouverte attendue sur data.gouv.fr — à confirmer sur la fiche). |
| Questions servies | Q3 (faux positifs / négatifs) ; Q2 et Q4 en contexte. |

## Échelle des niveaux (documentation Météo-France)

| Niveau | Couleur | Danger |
|---|---|---|
| 1 | vert | faible |
| 2 | jaune | modéré |
| 3 | orange | élevé |
| 4 | rouge | très élevé |

## Points d'attention

- Heure UTC variable : `16:00:00Z` en 2024, `14:50:0xZ` en 2025–2026 → conversion en heure de Paris (D-004).
- Colonne `dep_nom` en 2025 au lieu de `nom_dep` ; zéro initial présent seulement en 2026 (D-005).
- Seine-et-Marne : niveau 1 les 120 jours de 2024 ; 2025 : 98 jours niveau 1, 21 niveau 2, 1 niveau 3 ; 2026 : 42 / 62 / 27 (aucun niveau 4).
- Indice **départemental** : il ne localise pas le danger dans le département.
- Aucune donnée d'octobre à mai : les feux de printemps ne sont pas couverts (D-017).
