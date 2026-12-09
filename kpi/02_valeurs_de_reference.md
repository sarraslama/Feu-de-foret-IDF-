# Valeurs de référence du jeu collectif v0

Indicateurs définis dans `kpi/01_diagnostic_objectifs.md` (jeu collectif v0, objectifs O1 à O3) et dans les fiches individuelles de `kpi/individuels/`. Ce fichier donne les **valeurs mesurées** que le jeu v0 laissait « à mesurer ». Elles sont recalculées par `python run_pipeline.py` (`pipeline/kpi.py`) et écrites dans `kpi/resultats/`.

Définitions communes : grain département × jour de validité MDF ; horizon J+1 (bulletin de la veille) ou J+2 ; jours évaluables = saisons 2024 et 2025, la BDIFF s'arrêtant au 31/12/2025 (D-006). VP, FP, FN et VN sont définis dans la fiche I1.

## I1 — Jours avec feu recensé restant sous le seuil (KPI principal) · G1 · G2

Formules : **I1 = 100 × FN / (VP + FN)** ; **G1 = 100 × FP / (VP + FP)** ; **G2 = 100 × (VP + FP) / jours**.
Source : `kpi/resultats/q3_confusion_77.csv` et `q3_confusion_idf.csv`, colonnes `I1_…`, `G1_…`, `G2_…`.

### Seine-et-Marne (77), J+1

| Saisons | Seuil N | Jours | VP | FP | FN | VN | **I1** | G1 | G2 |
|---|---|---|---|---|---|---|---|---|---|
| 2024 | 2 / 3 / 4 | 120 | 0 | 0 | 6 | 114 | 100 % | non calculable (aucun jour signalé) | 0 % |
| 2025 | 2 | 120 | 6 | 16 | 18 | 80 | **75,0 %** | 72,7 % | 18,3 % |
| 2025 | 3 | 120 | 0 | 1 | 24 | 95 | **100 %** | 100 % | 0,8 % |
| 2024 + 2025 | 2 | 240 | 6 | 16 | 24 | 194 | **80,0 %** | 72,7 % | 9,2 % |
| 2024 + 2025 | 3 | 240 | 0 | 1 | 30 | 209 | **100 %** | 100 % | 0,4 % |
| 2024 + 2025 | 4 | 240 | 0 | 0 | 30 | 210 | 100 % | non calculable | 0 % |

En J+2 : mêmes ordres de grandeur (I1 = 80,0 % pour N = 2 sur 2024 + 2025).

### Île-de-France (8 départements), J+1, 2024 + 2025

| Seuil N | Jours | VP | FP | FN | VN | **I1** | G1 | G2 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 920 | 8 | 117 | 25 | 1 770 | **75,8 %** | 93,6 % | 6,5 % |
| 3 | 1 920 | 0 | 3 | 33 | 1 884 | **100 %** | 100 % | 0,2 % |
| 4 | 1 920 | 0 | 0 | 33 | 1 887 | 100 % | non calculable | 0 % |

### Lecture

- Au seuil N = 3 (« danger élevé »), **aucun** jour avec feu recensé n'était signalé en 2024-2025.
- N = 2 capte un jour avec feu sur cinq dans le 77 (I1 = 80 %), mais près de trois jours signalés sur quatre sont sans feu recensé (G1 = 72,7 %).
- Le volume est faible : 30 jours avec feu en 77, dont seulement 6 en 2024, où le niveau est resté à 1. La saison 2024 n'est pas lisible seule (garde-fou : moins de 10 feux).

## I4 — Part des feux recensés dans les communes sélectionnées (77, 2006-2025)

Source : `kpi/resultats/q1_communes_77.csv` (colonne `part_cumulee_pct`).

| Sélection | Part des feux |
|---|---|
| Fontainebleau seule | 51,2 % |
| 5 communes les plus touchées | 65,2 % |
| **10 communes les plus touchées (candidate pour Z10)** | **73,4 %** |
| 20 communes | 81,6 % |

La liste Z10 doit être fixée **avant** la saison, à partir de la période retenue par l'objectif O3 (2023-2025 ou 2006-2025 : à trancher).

## I5 — Part des feux estivaux (juin-septembre) dans une plage horaire fixée (77, 2006-2025)

187 feux estivaux. Source : `fait_incendies` (`mois`, `heure`).

| Plage horaire (heure de première alerte) | Part des feux estivaux |
|---|---|
| 12h-18h | 54,0 % |
| 12h-19h | 57,2 % |
| 10h-20h | 74,9 % |

## Valeurs que le pipeline ne peut pas fournir

| Indicateur | Ce qui manque |
|---|---|
| I2 (couverture par un dispositif) | Localisation et horaires réels des dispositifs du SDIS |
| I3 (réduction des feux majeurs dans Z10) | Liste Z10 validée ; données 2027 |
| G3 (heures réalisées / enveloppe B) | Enveloppe B et heures réalisées (SDIS) |

## Points du jeu v0 vérifiés depuis le 20 novembre

| Point laissé « à vérifier » dans la v0 | Résultat | Référence |
|---|---|---|
| Correspondance des codes 1 à 4 de la Météo des forêts | 1 faible, 2 modéré, 3 élevé, 4 très élevé | Journal D-003 |
| Convention de date des bulletins | Bulletin publié vers 17 h ; `niveau_j1` vaut pour le lendemain, `niveau_j2` pour le surlendemain | Journal D-004, glossaire « Horizon J+1 / J+2 » |
| Millésimes de l'artificialisation en Île-de-France | 2017 → 2021 en Seine-et-Marne, 2018 → 2021 ailleurs | Fiche artificialisation |
| Unité des surfaces du MOS | m² (convertis en hectares dans le modèle) | Fiche MOS |
| Valeur de référence de I1 | Mesurée ci-dessus (77, 2024-2025, J+1) | `kpi/resultats/q3_confusion_77.csv` |

## Où retrouver ces indicateurs

Le tableau de bord (`restitution/app.py`, page « L'indice Météo des forêts ») recalcule I1, G1 et G2 pour le seuil, l'horizon et les saisons choisis ; les pages « Où ? » et « Quand ? » donnent I4 et I5.
