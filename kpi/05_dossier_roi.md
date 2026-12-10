# Dossier de ROI prévisionnel — pilote de surveillance ciblée à Fontainebleau

**Objectif de rang 1 :** O1 — améliorer la couverture des feux dans l'espace et le temps (`kpi/04_classement_objectifs.md`).
**Horizon :** trois saisons, 2027 à 2029.
**Calcul :** `pipeline/roi.py`, recalculé par `python run_pipeline.py` ; résultats dans `kpi/resultats/roi_*.csv` ; simulation interactive dans le tableau de bord, page « 5. Recommandation et ROI ».
**Statut :** ROI prévisionnel. Le pilote n'a pas eu lieu : ce dossier dit ce qui doit être vrai pour qu'il vaille son coût, et ce qu'il faudra observer pour le vérifier.

> **En bref.** Sur trois saisons, le pilote coûte environ **63 k€** (32 à 90 k€). Le créneau visé n'a brûlé que **1,1 ha par saison** en moyenne : même en évitant tous ses feux, le bénéfice monétaire plafonne à 31 k€. Le pilote n'est rentable en euros que si un feu évité vaut en moyenne plus de **114 k€**, c'est-à-dire s'il empêche un feu d'environ 13 ha, plus grand que tout feu observé dans ce créneau. La décision repose donc sur la protection des personnes et du massif, pas sur un retour financier.

## 1. Ce qui est recommandé

Surveillance renforcée à Fontainebleau, d'avril à août 2027, de 12 h à 18 h, les mercredis et dimanches, par une équipe de deux agents. Les neuf autres communes prioritaires servent de groupe témoin.

| Paramètre | Valeur | Statut |
|---|---:|---|
| Jours de surveillance (mercredis et dimanches, avril-août 2027) | 43 | Calculé (calendrier) |
| Heures par jour | 6 | Calculé (créneau 12 h-18 h) |
| Heures-équipe par saison | 258 | Calculé (43 × 6) |
| Agents par équipe | 2 | Hypothèse |
| Heures-agent par saison | 516 | Calculé |

## 2. Plafond du bénéfice, calculé sur la couche nettoyée

Historique du 77 : 2012-2025 (14 saisons ; aucun feu recensé dans le 77 avant 2012).

| Mesure à Fontainebleau, dans le créneau du pilote | Valeur | Statut |
|---|---:|---|
| Feux recensés | 26 en 14 saisons, **1,86 par saison** | Calculé |
| Surface brûlée | 15,3 ha, **1,09 ha par saison**, 0,59 ha par feu | Calculé |
| Plus grand feu du créneau | 6,5 ha (2014) | Calculé |
| Plafond sur 3 saisons (100 % des feux évités) | **5,6 feux et 3,3 ha** | Calculé |

Ces 26 feux décrivent le volume exposé au ciblage, **pas** des feux évitables.

## 3. Coûts

Aucun coût du SDIS 77 n'est fourni (D-015). Le scénario optimiste utilise un montant officiel : l'indemnité horaire de base des sapeurs-pompiers volontaires (arrêté du 29 septembre 2026 : 10,63 €/h pour un sous-officier, 9,42 €/h pour un caporal, soit 10,03 €/h en moyenne pour l'équipe). Les autres montants sont des hypothèses à remplacer par les coûts du SDIS.

### Coût initial (une fois)

| Poste | Prudent | Central | Optimiste | Statut |
|---|---:|---:|---:|---|
| Préparation du planning, briefing, protocole de suivi | 48 h × 45 € = 2 160 € | 40 h × 40 € = **1 600 €** | 32 h × 30 € = 960 € | Hypothèse |

### Coûts récurrents (par saison)

| Poste | Prudent | Central | Optimiste | Statut |
|---|---:|---:|---:|---|
| Personnel (516 h-agent) | 38 €/h → 19 608 € | 25 €/h → **12 900 €** | 10,03 €/h → 5 175 € | Optimiste sourcé (SPV) ; autres hypothèses |
| Véhicule et fonctionnement (258 h) | 25 €/h → 6 450 € | 20 €/h → **5 160 €** | 15 €/h → 3 870 € | Hypothèse |
| Coordination | 40 h → 1 800 € | 32 h → **1 280 €** | 24 h → 720 € | Hypothèse |
| Mesure et bilan | 24 h → 1 080 € | 20 h → **800 €** | 12 h → 360 € | Hypothèse |
| Saisie des journaux de mission (coût caché) | 484 € | **430 €** | 323 € | Hypothèse (15 min par jour) |
| **Total par saison** | **29 422 €** | **20 570 €** | **10 448 €** | |

**Coûts cachés non chiffrés :** temps des agents retiré d'autres missions (coût économique, même sans dépense budgétaire), remplacements, primes du dimanche, déplacements hors créneau, intégration du tableau de bord au système d'information du SDIS.

**Option non incluse :** renfort les jours de niveau jaune (environ 11 jours par saison), soit 4 620 € par saison au scénario central.

### Coût total sur l'horizon

Coût total = coût initial + coût récurrent × 3 saisons.

| Scénario | Coût initial | Coût par saison | **Coût total 2027-2029** |
|---|---:|---:|---:|
| Prudent | 2 160 € | 29 422 € | **90 425 €** |
| Central | 1 600 € | 20 570 € | **63 310 €** |
| Optimiste | 960 € | 10 448 € | **32 304 €** |

## 4. Bénéfices

| Famille | Bénéfice | Indicateur qui le mesurera | Valeur | Statut |
|---|---|---|---:|---|
| Direct | Surveillance présente aux lieux et heures des feux | I2 | À mesurer en 2027 | À obtenir du SDIS |
| Direct | Heures de surveillance mieux employées | G3 | À mesurer en 2027 | À obtenir du SDIS |
| Évité | Interventions évitées | Feux du créneau vs témoins | 300 / **600** / 1 200 € par feu | Hypothèse |
| Évité | Surfaces brûlées évitées | Surface du créneau vs témoins | **8 550 € par hectare** | Sourcé (valeur ONF, citée par UFC-Que Choisir) |
| Non monétaire | Protection des promeneurs, des habitations et du massif | Feux à proximité des bâtiments, surfaces (C1) | Non monétisé | Non monétaire |

Valeur d'un feu évité au scénario central : 600 € + 0,59 ha × 8 550 € = **5 621 €**.

## 5. ROI par scénario

ROI = (bénéfices − coûts) / coûts, sur trois saisons.

| Scénario | Coûts | Effet sur les feux du créneau | Feux évités en 3 saisons | Bénéfice | **ROI** | Délai de retour |
|---|---|---:|---:|---:|---:|---|
| Prudent (coûts hauts, aucun effet) | 90 425 € | 0 % | 0 | 0 € | **−100 %** | Aucun |
| Central | 63 310 € | 10 % | 0,56 | 3 132 € | **−95 %** | Aucun |
| Optimiste (coûts SPV, effet fort) | 32 304 € | 25 % | 1,39 | 8 665 € | **−73 %** | Aucun |

Un nombre décimal de feux est une espérance sur trois saisons, pas une fraction de feu.

## 6. Échéancier (scénario central)

| Saison | Coût | Bénéfice | Flux net | Cumul net |
|---|---:|---:|---:|---:|
| 2027 (avec préparation) | 22 170 € | 1 044 € | −21 126 € | −21 126 € |
| 2028 | 20 570 € | 1 044 € | −19 526 € | −40 652 € |
| 2029 | 20 570 € | 1 044 € | −19 526 € | **−60 178 €** |

**Délai de retour :** jamais atteint sur l'horizon, dans aucun scénario. Avec les coûts centraux, il faudrait éviter **7,4 ha** de surface brûlée en trois saisons pour couvrir le coût, alors que le créneau n'en a brûlé que 3,3 ha en moyenne sur trois saisons.

## 7. Sensibilité et hypothèse critique

On fait varier un paramètre à la fois à partir du scénario central (`kpi/resultats/roi_sensibilite.csv`).

| Paramètre | Valeurs testées | ROI obtenu | La décision change-t-elle ? |
|---|---|---|---|
| Effet sur les feux | 0 % → 100 % | −100 % → −51 % | Non |
| Coût d'une intervention évitée | 300 € → 5 000 € | −95 % → −91 % | Non |
| Coût horaire d'un agent | 10 € → 38 € | −92 % → −96 % | Non |
| Agents par équipe | 1 → 3 | −93 % → −96 % | Non |
| **Valeur d'un feu évité** | 1 k€ → 200 k€ | −99 % → **+76 %** | **Oui, au-delà de 114 k€** |

**Hypothèse critique : la valeur d'un feu évité**, combinée à l'effet du pilote. Avec 10 % d'effet, chaque feu évité doit valoir au moins 113 630 €, soit l'équivalent d'environ 13 ha. Aucun feu du créneau n'a dépassé 6,5 ha depuis 2012. Le pilote ne peut donc se justifier en euros que s'il empêche un feu majeur, événement rare et non observé dans l'historique du créneau.

## 8. Ce qu'il faudrait observer pour confirmer le ROI

Détail dans `kpi/03_attribution.md`.

1. Une couverture I2 élevée et des heures G3 conformes au plan : sans elles, le pilote n'a pas eu lieu comme prévu.
2. Une baisse des feux ou des surfaces du créneau à Fontainebleau **plus forte que chez les témoins**, par rapport à la référence 2012-2025.
3. Le coût réel d'une intervention feu de végétation au SDIS 77, pour remplacer les hypothèses de 300 à 1 200 €.
4. Un feu évité de grande taille : c'est le seul cas où le ROI devient positif.

Une saison ne suffira pas : le nombre de feux du créneau varie jusqu'à 4 d'une année à l'autre, alors qu'un effet de 10 % représente 0,19 feu par saison.

## 9. Données à demander au SDIS 77

1. Composition d'une équipe de surveillance et statut des agents (volontaires ou professionnels), coût horaire complet.
2. Primes du dimanche, heures supplémentaires, remplacements.
3. Véhicule utilisé et coût horaire ou kilométrique.
4. Coût moyen d'une intervention feu de végétation et méthode de calcul.
5. Journaux de mission anonymisés : horaires prévus et réalisés, secteurs couverts, alertes, arrivée des moyens.
6. Critère de succès validé par la direction.

## 10. Phrase pour la soutenance

« Notre pilote représente 258 heures-équipe par saison à Fontainebleau. Il coûte environ 63 000 € sur trois ans, entre 32 000 et 90 000 € selon le statut des agents. Le créneau visé brûle en moyenne un hectare par saison : même en évitant tous ses feux, on ne rembourse pas le coût. Le ROI financier est négatif ; il ne devient positif que si le pilote empêche un feu majeur. Nous le recommandons pour la protection du massif et des promeneurs, en le mesurant d'abord par la couverture réellement assurée et en le comparant à neuf communes témoins. »
