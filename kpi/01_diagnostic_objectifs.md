# K1–K2 — Diagnostic et objectifs

Questions : `docs/specification.md`, section 2. Chiffres : `kpi/resultats/` (générés par `python run_pipeline.py`).

## Diagnostic stratégique

| Élément | Contenu |
|---|---|
| Stratégie | Le SDIS 77 veut préparer la saison 2027 : concentrer prévention et surveillance là et quand les feux surviennent, et savoir quand renforcer ses moyens à partir de la Météo des forêts. |
| **Établi** (mesuré dans les données) | 293 feux en Seine-et-Marne de 2006 à 2025 (84 % des feux d'IDF), dont 71 % depuis 2020. Fontainebleau concentre 51 % des feux et 59 % de la surface brûlée du 77 ; les 5 premières communes, 65 % des feux. 59 % des alertes ont lieu entre 12h et 18h ; 79 % des feux entre avril et août. 36 % des feux tombent hors de la saison couverte par la MDF (juin–septembre). En 2024–2025, aucun feu du 77 n'a eu lieu un jour prévu au niveau ≥ 3. |
| **Supposé** | La MDF sous-estime le danger local de la forêt de Fontainebleau, car elle est calculée pour tout le département. Les feux du 77 sont surtout d'origine humaine (fréquentation, travaux). |
| Hypothèse et verdict | *« Le niveau MDF prévu permet de savoir quels jours renforcer. »* → **Non vérifiée en l'état** : sur 2024–2025, la part de jours avec feu est un peu plus élevée les jours au niveau 2 (6 sur 22, 27 %) que les jours au niveau 1 (24 sur 218, 11 %), mais le volume est très faible et le niveau 3 n'a été atteint qu'une fois. *« La nature des feux est surtout humaine »* → **partiellement établi** : en IDF, sur les 131 feux dont la nature est renseignée (37,8 %), 1 seul est d’origine naturelle. |
| Limites | Feux recensés seulement (type F) ; pas d'heure réelle de départ ; deux saisons croisables ; aucune donnée de moyens ; aucune météo observée. |

### L'hypothèse est-elle utile ? (test de la séance K3)

1. Si le niveau MDF annonce bien les jours à feux, le SDIS renforce les jours de niveau ≥ N ; sinon, il doit renforcer selon le calendrier (mois, heures) et les lieux (Q1, Q2).
2. La variable est connue avant la décision : oui, le bulletin paraît la veille vers 17 h (J+1).
3. Apporte-t-elle quelque chose que le calendrier ne dit pas déjà ? C'est précisément ce que mesure Q3.

## Objectifs

Formulations demandées : une action, un objectif non SMART, un objectif SMART.

### O1 — Q3 : fiabilité du déclenchement sur la Météo des forêts

| Formulation | Texte |
|---|---|
| Action | Recalculer chaque fin de saison la matrice de confusion du seuil MDF. |
| Objectif (non SMART) | Réduire les feux qui surviennent quand le dispositif n'est pas renforcé. |
| **Objectif SMART** | **Pour la saison 2027 (1er juin – 30 septembre), faire passer la part des feux du 77 survenus un jour sous le seuil de renfort de 100 % (référence 2024–2025, N = 3, J+1) à 50 % au plus, sans que la part des jours de renfort sans feu dépasse 80 % (référence 2025, N = 2 : 72,7 %).** |
| Situation de référence | I-Q3a = 100 % (36 feux sur 36, N = 3) ; 72,2 % (26 sur 36, N = 2). I-Q3b = 72,7 % (N = 2). |
| Test de cohérence | On peut atteindre l'objectif sans servir la stratégie en abaissant N à 1 (tous les jours en renfort) : le contrepoids I-Q3b l'empêche. |

### O2 — Q2 / Q4 : couverture de la surveillance

| Formulation | Texte |
|---|---|
| Action | Positionner des patrouilles l'après-midi en forêt de Fontainebleau. |
| Objectif (non SMART) | Mieux couvrir les moments où les feux démarrent. |
| **Objectif SMART** | **D'ici au 31/10/2027, organiser la surveillance pour que le créneau et la période couverts contiennent au moins 75 % des feux historiques du 77, avec au plus 25 % du temps de l'année (référence : mars–septembre × 10h–20h = 75,8 % des feux pour 24,3 % du temps).** |
| Situation de référence | `q4_scenarios_ciblage_77.csv`. |
| Test de cohérence | Atteignable sur le papier sans changement réel (la grille existe déjà) : il faut suivre aussi les feux 2027 détectés hors créneau (I-Q4b). |

### O3 — Q1 : connaissance des zones prioritaires

| Formulation | Texte |
|---|---|
| Action | Publier chaque année la liste des communes les plus touchées. |
| Objectif (non SMART) | Mieux connaître les zones les plus touchées. |
| **Objectif SMART** | **Avant le 1er mars 2027, établir et faire valider par le SDIS 77 la liste des 10 communes prioritaires (73,4 % des feux 2006–2025), puis mesurer après la saison 2027 la part des feux 2027 survenus dans ces communes (référence 2006–2025 : 73,4 %).** |
| Situation de référence | `q1_communes_77.csv`. |
| Test de cohérence | La liste peut se « réaliser » d'elle-même si l'on surveille plus ces communes (on y détecte plus de petits feux) : suivre aussi la surface brûlée. |

## Objectifs retenus pour la suite

O1 (principal pour Q3), O2 (Q2–Q4), O3 (Q1). À fusionner avec les objectifs individuels des autres membres du groupe.
