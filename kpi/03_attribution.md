# Plan d'attribution du pilote 2027

Recommandation évaluée : surveillance renforcée à **Fontainebleau**, d'avril à août, de 12 h à 18 h, les mercredis et dimanches (voir `kpi/04_classement_objectifs.md`).
Le pilote n'a pas eu lieu : ce document fixe **avant** la saison ce qui sera comparé, sur quelle période et avec quelle règle de lecture. Calcul : `pipeline/roi.py`, résultats dans `kpi/resultats/roi_exposition_creneau_77.csv`.

## 1. Ce qui se vérifie déjà sur les données

| Élément | Valeur mesurée sur la couche nettoyée | Source |
|---|---|---|
| Historique disponible pour le 77 | 14 saisons, 2012 à 2025 (premier feu recensé dans le 77 en 2012) | `data/mart/fait_incendies.csv` |
| Feux recensés à Fontainebleau | 150 sur 293 dans le 77 (51,2 %) | idem |
| Feux à Fontainebleau dans le créneau du pilote | 26 en 14 saisons, soit **1,86 par saison** | `roi_exposition_creneau_77.csv` |
| Même créneau, tous les jours de la semaine | 73 feux, soit 5,2 par saison | idem |
| Surface brûlée dans le créneau du pilote | 15,3 ha en 14 saisons, soit **1,09 ha par saison** (0,59 ha par feu) | idem |
| Champs nécessaires | date et heure de première alerte, commune, surface : renseignés pour les 150 feux de Fontainebleau | `docs/qualite/rapport-qualite.md` |

## 2. Situation de référence et bruit

- **Référence retenue :** moyenne 2012-2025 du créneau, à périmètre identique (même commune, mêmes mois, mêmes heures, mêmes jours). On garde toute la série plutôt que 2023-2025 : trois saisons donnent 1,3 feu par saison, mais avec un écart d'une année à l'autre aussi grand que la moyenne.
- **Bruit :** dans le créneau du pilote, le nombre de feux varie de 0 à 5 par saison (écart-type 1,5) ; la plus forte variation d'une saison à la suivante est de **4 feux** (2014 → 2015).
- **Seuil d'alerte :** plus de 5 feux dans le créneau en une saison (au-delà du maximum observé) → réunion de bilan avant la saison suivante.
- **L'écart visé dépasse-t-il le bruit ?** Non. Un effet de 10 % représente 0,19 feu évité par saison, vingt fois moins que la variation habituelle. Une baisse du nombre de feux sur une ou trois saisons **ne pourra pas** être attribuée au pilote. C'est pourquoi le pilote est d'abord évalué sur ce qu'il maîtrise : la couverture (I2) et les heures engagées (G3).

## 3. Groupe de comparaison

| Critère | Choix |
|---|---|
| Territoire traité | Fontainebleau (77186) |
| Communes témoins | Les 9 communes classées 2 à 10 dans le 77 : Nemours, Noisy-sur-École, Larchant, Arbonne-la-Forêt, Le Vaudoué, Recloses, Montigny-sur-Loing, Villiers-sous-Grez, Montereau-Fault-Yonne |
| Règle de sélection | Rang Q1 (nombre de feux 2012-2025), fixée avant 2027 : on ne change pas la liste après avoir vu les résultats |
| Comparabilité testée | Même département et même niveau Météo des forêts (prévision départementale) ; communes du massif de Fontainebleau ou voisines, sauf Montereau-Fault-Yonne. Les nombres annuels de feux évoluent ensemble : corrélation **0,72** entre Fontainebleau et les témoins sur 2012-2025. |
| Limite | Les témoins ont peu de feux dans le créneau (11 en 14 saisons) : la comparaison se fait sur le total annuel et sur le créneau tous jours confondus (31 feux) |
| Même mesure | BDIFF, date de première alerte, même définition du créneau, même pipeline (`run_pipeline.py`) |

## 4. Règle de lecture

Effet attribuable = évolution à Fontainebleau − évolution dans les communes témoins, chacune mesurée par rapport à sa propre moyenne 2012-2025, sur le même créneau.

| Observation après 2027-2029 | Lecture |
|---|---|
| Fontainebleau baisse, les témoins restent stables | Effet possible du pilote, à confirmer sur une saison de plus |
| Les deux baissent autant | Contexte (météo, fréquentation), pas d'effet attribuable |
| Fontainebleau stable, I2 élevé et G3 respecté | Le dispositif est en place mais sans effet visible : réexaminer le créneau |
| I2 faible | Le pilote n'a pas été réalisé comme prévu : pas de conclusion sur l'effet |

## 5. Ce qu'il faudra observer pour confirmer le ROI

1. **I2** — part des alertes du créneau survenues pendant une mission réellement réalisée (journaux de mission du SDIS).
2. **G3** — heures réalisées / heures prévues (258 heures-équipe par saison).
3. Nombre et surface des feux du créneau à Fontainebleau et chez les témoins, comparés à leur référence 2012-2025.
4. Délai entre première alerte et arrivée des moyens, si le SDIS le fournit.
5. Coût réel du pilote et coût moyen d'une intervention feu de végétation au SDIS 77.
