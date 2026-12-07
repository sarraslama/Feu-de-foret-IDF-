# K3–K4 — Fiches d'indicateurs et garde-fous

Les valeurs sont recalculées par `python run_pipeline.py` (`pipeline/kpi.py`) et écrites dans `kpi/resultats/`. Paramètres : `pipeline/config.py`. Les règles (seuils, définitions) sont fixées **avant** la lecture des résultats (D-007).

## Jeu d'indicateurs

| Code | Question | Indicateur | Rôle |
|---|---|---|---|
| **I-Q3a** | Q3 | Taux de feux survenus un jour sous le seuil MDF | **Principal** |
| I-Q3b | Q3 | Part des jours en alerte sans feu recensé | Contrepoids de I-Q3a |
| I-Q1 | Q1 | Part des feux du 77 dans les K communes prioritaires | Secondaire |
| I-Q2 | Q2 | Part des feux du 77 dans la fenêtre mois × créneau horaire | Secondaire |
| I-Q4 | Q4 | Part des feux couverts par un scénario de ciblage, rapportée à l'effort en temps | Secondaire (prépare la décision de moyens) |

---

## I-Q3a — Taux de feux survenus un jour sous le seuil (principal)

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | Q3 ; objectif O1 (`kpi/01_diagnostic_objectifs.md`). |
| 2. Formule | **Numérateur** : nombre de feux recensés en 77 un jour dont le niveau MDF prévu (J+1) est < N. **Dénominateur** : nombre de feux recensés en 77 pendant les jours couverts et évaluables de la MDF. Unité : %. |
| 3. Paramètres | Seuil N ∈ {2, 3, 4} (référence 3) ; horizon J+1 ou J+2 ; département (77 ou IDF) ; saison. |
| 4. Périmètre, période, granularité, fréquence | 77 ; saisons MDF 2024 et 2025 ; grain département × jour de validité ; calcul annuel en fin de saison. |
| 5. Source et champs | `data/mart/fait_jour_departement.csv` (`niveau_prevu_j1`, `niveau_prevu_j2`, `nb_incendies`, `evaluable`) ← BDIFF (`Date de première alerte`, `Département`) × MDF (`date`, `num_dep`, `niveau_j1`, `niveau_j2`). |
| 6. Lignes utilisables | 100 % des 240 jours 77 de 2024–2025 (aucun niveau vide, RQ2) ; 100 % des feux ont date et département (RQ1). 36 feux 77 dans les fenêtres MDF. |
| 7. Proxy et biais | « Jour avec feu » = jour de **première alerte** d'un feu recensé BDIFF : un feu de plusieurs jours compte un seul jour ; les petits feux non recensés manquent → le taux est calculé sur des feux connus seulement. Un feu d'origine humaine un jour de danger faible n'est pas une erreur de l'indice → **surestime** les défauts de l'indice. |
| 8. Décision éclairée | Taux élevé : le seuil N ne sert pas à décider des renforts → abaisser N ou compléter par le calendrier (Q2) et les lieux (Q1). Taux faible : N peut rester, à condition que I-Q3b reste acceptable. |
| 9. Propriétaire | Calcul : responsable pipeline (Sarra Slama). Relecture : responsable qualité (Yassmine Kenane). |

**Valeurs (77, J+1)** — `kpi/resultats/q3_confusion_77.csv`

| Saison | Feux | N = 2 | N = 3 | N = 4 |
|---|---|---|---|---|
| 2024 | 6 (non lisible : < 10 feux) | 100 % | 100 % | 100 % |
| 2025 | 30 | 66,7 % (20 / 30) | 100 % | 100 % |
| 2024 + 2025 | 36 | 72,2 % (26 / 36) | **100 %** | 100 % |

En J+2, les résultats sont quasi identiques (69,4 % pour N = 2 sur 2024–2025).

**Changer un paramètre (exercice K3)** : passer de N = 3 à N = 2 fait baisser le taux de 100 % à 72,2 % ; la décision devient « N = 2 capte au moins une partie des feux ». Ce qui ne change pas : la définition d'un feu, le grain, la période, et le fait que 36 % des feux du 77 (2006–2025) surviennent hors saison MDF, donc hors du champ de l’indicateur.

## I-Q3b — Part des jours en alerte sans feu recensé (contrepoids)

| Rubrique | Contenu |
|---|---|
| 2. Formule | Jours de niveau ≥ N sans feu recensé / jours de niveau ≥ N. |
| 3–6. | Mêmes paramètres, période, source et lignes que I-Q3a. |
| 7. Proxy et biais | Un jour « sans feu » peut avoir connu un petit feu non recensé, ou un feu évité grâce à la prévention → **surestime** les fausses alertes. |
| 8. Décision | Si I-Q3b dépasse 80 %, le renfort coûte des jours « pour rien » : ne pas abaisser N davantage. |

**Valeurs (77, J+1)** : 2025, N = 2 : **72,7 %** (16 jours sur 22) ; N = 3 : 100 % (1 jour sur 1) ; 2024 : aucun jour en alerte (non calculable). IDF, 2025, N = 2 : 93,5 % (115 / 123).

## I-Q1 — Part des feux dans les K communes prioritaires

| Rubrique | Contenu |
|---|---|
| 2. Formule | Feux du 77 dans les K communes ayant le plus de feux sur 2006–2025 / feux du 77. |
| 3. Paramètres | K ∈ {1, 5, 10, 20} ; période de référence pour classer les communes. |
| 5. Source | `fait_incendies` (`code_insee`), `dim_commune` (surface boisée, artificialisation). |
| 6. Lignes utilisables | 100 % (code INSEE toujours rempli). |
| 7. Proxy et biais | Classement par nombre de feux (la surface est fournie à côté) ; une commune très surveillée détecte plus de petits feux → **surestime** les communes déjà surveillées. |
| 8. Décision | Liste des communes où concentrer prévention et patrouilles. |

**Valeurs** : K = 1 (Fontainebleau) 51,2 % ; K = 5 : 65,2 % ; K = 10 : 73,4 % ; K = 20 : 81,6 %. 73 communes touchées sur 507. Médiane de la part boisée : 24,9 % pour les communes touchées contre 13,2 % pour les autres.

## I-Q2 — Part des feux dans une fenêtre mois × créneau

| Rubrique | Contenu |
|---|---|
| 2. Formule | Feux du 77 dont la première alerte tombe dans la fenêtre / feux du 77. |
| 3. Paramètres | Mois (ex. mars–septembre) ; créneau (ex. 10h–20h). |
| 7. Proxy et biais | Heure d'alerte ≠ heure de départ (D-011) → décale vers des heures plus tardives ; sous-estime la nuit. |
| 8. Décision | Calendrier des patrouilles et des guets. |

**Valeurs** : après-midi (12h–18h) 59,0 % ; 10h–20h 80,2 % ; avril–août 79,2 % ; mars–septembre 94,2 % ; hors juin–septembre 36,2 %.

## I-Q4 — Couverture d'un scénario de ciblage

| Rubrique | Contenu |
|---|---|
| 2. Formule | Part des feux couverts (communes × mois × créneau) ; à lire avec l'effort relatif en temps = (mois / 12) × (heures / 24). |
| 7. Proxy et biais | Rétrospectif : suppose que 2027 ressemblera à 2006–2025 ; l'effort en temps n'est pas un coût (aucune donnée de moyens, D-015). |
| 8. Décision | Choisir un scénario de surveillance et le chiffrer avec le SDIS. |

**Valeurs (extrait)** — `kpi/resultats/q4_scenarios_ciblage_77.csv`

| Scénario | Feux couverts | Surface couverte | Effort en temps |
|---|---|---|---|
| Toutes communes, mars–sept., 10h–20h | 75,8 % | 91,2 % | 24,3 % |
| Top 10 communes, mars–sept., 10h–20h | 54,9 % | 72,1 % | 24,3 % |
| Fontainebleau seule, mars–sept., 10h–20h | 37,5 % | 52,8 % | 24,3 % |
| Toutes communes, juin–sept. (saison MDF), 10h–20h | 47,8 % | 59,7 % | 13,9 % |

---

## K4 — Effets pervers et garde-fous

| Indicateur | Détournement possible | Garde-fou | Risque résiduel |
|---|---|---|---|
| I-Q3a | Abaisser N au minimum : plus aucun feu « sous le seuil ». | **Contrepoids** I-Q3b affiché à côté ; **règle fixée à l'avance** (N et horizon écrits avant les résultats, D-007). | Un jour de renfort sans feu n'est pas forcément une fausse alerte : le dispositif a pu éviter le feu. |
| I-Q3a | Choisir la date qui arrange (alerte, extinction). | Date de première alerte imposée (glossaire). | Feux de plusieurs jours rattachés à un seul jour. |
| I-Q3a | Retenir la seule saison favorable (cherry picking). | Résultat par saison **et** cumulé ; **seuil plancher** : non lu sous 10 feux (2024 = 6 feux). | Deux saisons seulement. |
| I-Q1 | Stigmatiser une commune dans un classement. | **Volume** (nombre de feux) et surface brûlée affichés ; rapport à la surface boisée (feux / 1 000 ha). | Les communes très fréquentées restent en tête. |
| I-Q2 / I-Q4 | Élargir la fenêtre jusqu'à « couvrir » 100 %. | Effort en temps affiché à côté de la couverture. | L'effort en temps n'est pas un coût. |
| Tous | Lire une corrélation comme une cause. | Mention systématique « recensé », « proxy », « rétrospectif » ; **contrôle par échantillon** : relire 10 feux et 10 jours d'alerte par saison. | — |

## Pre-mortem

« En octobre 2027, l'indicateur I-Q3a est tombé à 30 % mais le SDIS n'a pas eu moins de feux » : causes possibles → N abaissé à 1 (vérifier I-Q3b), feux 2027 encore non saisis dans la BDIFF au moment du calcul (vérifier la date d'export), saison 2027 exceptionnellement humide (regarder le volume de feux).
