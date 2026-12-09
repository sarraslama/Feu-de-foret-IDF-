---
updated: 2026-11-20
version: draft-1
---

# Spécification — Île-de-France

Groupe :
 Chef de projet : BOUHADAD FATIHA
 Responsable pipeline et modèle : SLAMA SARRA
 Responsable qualité et conformité : KENANE YASSMINE
 Responsable sources : MARAGHNI TAKWA

 

## 1. La décision

Le commanditaire est la Direction du SDIS 77, dans le cadre d'une étude portant sur l'ensemble de l'Île-de-France. Le projet doit éclairer la préparation de la prévention et de la surveillance des feux de forêt : caractériser les territoires et les périodes concernés, évaluer la concordance du danger Météo des forêts avec les incendies recensés et orienter la réflexion sur les moyens. Une première restitution est attendue pour la soutenance du 11 décembre 2026 ; les conclusions devront distinguer les résultats descriptifs des recommandations opérationnelles qui nécessitent une validation du SDIS.

## 2. Les questions retenues

| N° | Question | Décision qu'elle éclaire | Proposée par |
|---|---|---|---|
| Q1 | Quelles sont les caractéristiques des zones les plus touchées par les incendies en Île-de-France ? | Repérer les territoires à examiner en priorité pour la prévention et la surveillance. | Groupe — attribution à confirmer |
| Q2 | À quelles périodes et à quels moments de la journée les départs de feux sont-ils les plus fréquents en Île-de-France ? | Décrire la saisonnalité et les créneaux horaires pour préparer l'organisation de la surveillance. | Groupe — attribution à confirmer |
| Q3 | Quelle est l'ampleur des faux positifs et des faux négatifs associés au seuil actuel de la Météo des forêts ? | Évaluer la concordance entre niveaux de danger et incendies recensés ; éclairer l'examen du seuil, sans décider seule d'un seuil opérationnel. | Sarra — à confirmer en groupe |
| Q4 | Comment répartir au mieux les budgets et les moyens opérationnels limités pour protéger les zones et périodes à risque ? | Éclairer des scénarios d'allocation et leur faisabilité, sous validation du commanditaire. | Groupe — attribution à confirmer |

Questions écartées : aucune question écartée n'a été documentée à ce stade. Toute exclusion ou reformulation devra être consignée dans `docs/journal-des-decisions.md` avec sa raison et son coût.

## 3. Les sources retenues

| Source | Fiche | Localisation | Mode de récupération | Champs utiles | Questions |
|---|---|---|---|---|---|
| BDIFF — incendies recensés | `docs/sources/fiche-bdiff.md` | `data/raw/Incendies.csv` | Export manuel BDIFF (IDF, type F, jusqu'au 31/12/2025) | `Année`, `Numéro`, `Département`, `Code INSEE`, `Date de première alerte`, surfaces, `Nature`, `Précision des surfaces` | Q1, Q2, Q3, Q4 |
| Météo des forêts | `docs/sources/fiche-meteo-des-forets.md` | `data/raw/mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv` | Archives CSV Météo-France (data.gouv.fr) | `date`, `num_dep`, `nom_dep`/`dep_nom`, `niveau_j1`, `niveau_j2` | Q3 (contexte Q2, Q4) |
| MOS IDF 2021/2025 (extrait forêts 2025) | `docs/sources/fiche-mos.md` | `data/raw/mos-…-ile-de-france.csv` (hors Git, D-013) | CSV fourni | `insee`, `mos2021`, `mos2025`, `st_area_sh`, `Geo Point`, `Geo Shape` | Q1, Q4 |
| Artificialisation — commune | `docs/sources/fiche-artificialisation.md` | `data/raw/artif-commune.csv` | CSV fourni | `commune_code`, `nom`, `departement_code`, `pourcent_artif_1/2`, `flux_surface_1_2`, `commune_surface` | Q1, Q4 ; référentiel communal (RQ7) |
| Artificialisation — département | `docs/sources/fiche-artificialisation.md` | `data/raw/artif-departement.csv` | CSV fourni | `departement_code`, `nom`, `pourcent_artif_1/2`, flux | Q1 (comparaison 77 / IDF) |

Inventaire : `docs/sources/inventaire.md`. Sources nécessaires mais non reçues : BDIFF 2026 ; météo observée (température, vent, humidité, pluie) ; seuil de renfort réellement utilisé par le SDIS ; budgets, effectifs, plannings, interventions (section 5). Elles ne sont pas simulées.

## 4. Les sources de référence

| Donnée | Sources concernées | Source de référence | Pourquoi |
|---|---|---|---|
| Incendie, date d'alerte, commune, surfaces | BDIFF | BDIFF | Seule base événementielle ; critères d'export documentés. |
| Niveau de danger J+1 / J+2 | MDF | Météo des forêts | Source dédiée ; ce n'est ni une météo observée ni une certitude de feu. |
| Code et nom de commune | BDIFF, MOS, artificialisation | Code INSEE ; référentiel = `artif-commune.csv` (1 267 communes IDF, millésime 2021) | Tous les codes des feux IDF y sont présents (RQ7). |
| Rattachement commune → département | BDIFF, artificialisation | `artif-commune.csv` (`departement_code`) ; contrôle : 2 premiers caractères du code INSEE (RQ1) | Cohérence vérifiée à 100 %. |
| Surface boisée | MOS, BDIFF (`Surface forêt`) | MOS pour la commune ; BDIFF pour la surface brûlée | Le MOS décrit le territoire, la BDIFF le feu. |
| Surface de la commune | artificialisation | `commune_surface` | Le MOS reçu ne couvre que les forêts. |
| Artificialisation | artificialisation | `artif-commune.csv` / `artif-departement.csv` | Mesure dédiée. |

## 5. Les manques

Matrice complète : `docs/sources/matrice.md`.

| Question | Ce qui manque | Décision | Ce que la décision coûte | Journal |
|---|---|---|---|---|
| Q1 | Type de végétation (`Type de peuplement` vide à 100 %), relief | Approximer par la part boisée MOS 2025 et l'artificialisation | On décrit l'exposition boisée, pas l'inflammabilité | D-009, D-010 |
| Q2 | Heure réelle de départ | Approximer par l'heure de première alerte | Décalage départ → alerte ; nuits sous-estimées | D-011, D-012 |
| Q3 | Feux 2026 ; seuil réellement utilisé par le SDIS ; météo observée | Évaluer sur 2024–2025, N = 2, 3, 4 fixés d'avance ; collecter BDIFF 2026 et le seuil auprès du SDIS | 2 saisons, 36 feux en 77 : résultats fragiles ; feux hors saison non couverts | D-006, D-007, D-017 |
| Q4 | Budgets, coûts, effectifs, plannings, interventions | Renoncer à l'optimisation budgétaire ; reformuler en scénarios de ciblage ; collecter des données agrégées auprès du SDIS | Réponse en part de feux couverts et en effort en temps, pas en euros ni en agents | D-015 |

## 6. Les incohérences repérées et les transformations nécessaires

| Sources | Nature | Exemple tiré du fichier | Transformation (code) |
|---|---|---|---|
| BDIFF | Métadonnées avant l'en-tête ; `;` | 3 lignes « Critères de sélection… » avant `Année;Numéro;…` | Lecture `skiprows=3`, métadonnées conservées dans le profil (`extract.lire_incendies`) |
| BDIFF | Clé non unique | `Numéro` 1422 en 2015 (Recloses) et en 2020 (Buthiers) | Clé `id_incendie = Année-Numéro` (D-008, RQ3) |
| BDIFF × MDF | Fuseau horaire | Alerte `2025-05-16 14:11:00` (heure locale) ; MDF `2025-06-03T14:50:06Z` (UTC) | Conversion en `Europe/Paris` (D-004) |
| MDF | Date de publication ≠ date de validité | Bulletin du 03/06/2025 → `niveau_j1` vaut pour le 04/06 | `date_validite_j1 = jour_publication + 1`, `j2 = + 2` |
| MDF | Nom de colonne | `nom_dep` (2024, 2026) / `dep_nom` (2025) | Renommage en `nom_dep` (D-005) |
| MDF | Code département | `1` (2024–2025) / `01` (2026) | Texte sur 2 caractères (D-005) |
| MDF | Séparateur | `,` (2024–2025) / `;` (2026) | Détection automatique |
| MDF × BDIFF | Recouvrement temporel | MDF 2026 jusqu'au 05/10/2026, BDIFF jusqu'au 05/11/2025 | 2026 marquée non évaluable (D-006) |
| MOS | Extrait filtré | `mos2025 = 1` (« Bois ou forêts ») sur 42 115 / 42 115 lignes | Interprété comme filtre, pas comme anomalie (D-009) ; agrégation par commune |
| MOS | Géométries vides | 305 `Geo Shape` vides (0,72 %) | Conservées pour les calculs non spatiaux (RQ5) |
| MOS | Unité | `st_area_sh = 1840.85757454` (m²) | Conversion en ha |
| Artificialisation | Millésimes différents | 77 : 2017 → 2021 ; autres : 2018 → 2021 | Comparaisons sur le millésime 2021 ; flux non comparés tels quels entre départements |
| Toutes | Codes géographiques | `Code INSEE`, `insee`, `commune_code` | Texte sur 5 caractères (D-002) |
| BDIFF | Surfaces en m² | `Surface parcourue (m2) = 650000` | Conservées en m², synthèses en ha (D-010) |

## 7. Conformité

| Champ | Source | Question | Décision | Technique |
|---|---|---|---|---|
| `Année`, `Numéro`, `Date de première alerte` | BDIFF | Q1–Q4 | Garder | Données d'événement, aucune personne nommée |
| `Département`, `Code INSEE`, `Nom de la commune` | BDIFF, MOS, artificialisation | Q1–Q4 | Garder | Restitution agrégée à la commune |
| Surfaces, `Précision des surfaces`, `Nature` | BDIFF | Q1, Q4 | Garder | Vides conservés |
| `Nombre de décès`, bâtiments détruits | BDIFF | aucune | **Écarter de la restitution** (conservés dans `data/clean/` seulement) | Minimisation : aucune question ne les justifie |
| `Type de peuplement` | BDIFF | aucune | Écarter | Vide à 100 % |
| `niveau_j1`, `niveau_j2` | MDF | Q3 | Garder | Donnée publique |
| Classes MOS, `Geo Point` | MOS | Q1, Q4 | Garder (centre pondéré des forêts par commune) | `Geo Shape` non chargé dans le modèle (volume) |
| Données nominatives d'agents, plannings individuels | non reçues | Q4 | Écarter si reçues ; demander des agrégats par centre ou par mois | Minimisation, accès restreint |

Risque de ré-identification par croisement : aucune donnée personnelle n'est reçue. Commune + date + heure + surface rendent un feu localisable, et parfois l'auteur identifiable localement (petites communes, feu « involontaire (particulier) »). La restitution publique se fait donc à la commune et au mois, sans liste détaillée des feux de moins de 3 par commune.

## 8. Historisation

| Source | Ce qui change dans le temps | Exemple | Ce que l'on garde |
|---|---|---|---|
| BDIFF | Nouveaux feux, corrections de fiches, critères d'export | Export « jusqu'au 2025-12-31 » ; ancien formulaire mentionné | Chaque export brut daté + empreinte SHA-256 (`data/raw/README.md`), jamais écrasé |
| MDF | Un fichier par saison | 2024, 2025, 2026 ; colonnes et séparateurs différents | Un fichier par saison, immuable ; date de publication UTC brute + dates de validité dérivées |
| MOS | Nouveau millésime (~4 ans) | 2021 et 2025 dans le même fichier | Fichier d'origine + empreinte ; pas d'écrasement d'un millésime |
| Artificialisation | Millésimes et flux | 2017/2018 → 2021 | Fichier d'origine ; millésimes en colonnes |
| Modèle | Recalcul à chaque exécution | `data/mart/` | Versionné dans Git (l'historique des commits garde chaque état) |

Principe : on ajoute une version, on n'écrase jamais. `python run_pipeline.py` reconstruit tout depuis `data/raw/` sans appel réseau.

## 9. Entrées attendues et qualité

| Source | Champs requis | Champs pouvant être vides (raison) | Clé et grain | Référentiel attendu | Période attendue |
|---|---|---|---|---|---|
| BDIFF | `Année`, `Numéro`, `Département`, `Code INSEE`, `Date de première alerte` | Surfaces de détail, `Nature`, précisions, impacts (formulaires inégalement remplis) ; vide ≠ 0 | (Année, Numéro) ; 1 incendie | Communes INSEE (artificialisation 2021) ; 8 départements IDF | 2006 → dernier export |
| MDF | `date`, `num_dep`, `niveau_j1`, `niveau_j2` | aucun | (département, jour de publication) ; 1 bulletin | 8 départements IDF ; niveaux 1–4 | Saison juin–septembre de chaque année |
| MOS | `insee`, `mos2025`, `st_area_sh` | `Geo Shape` (305 vides) | 1 polygone | Communes INSEE ; poste 1 « Bois ou forêts » | Millésimes 2021 et 2025 |
| Artificialisation commune | `commune_code`, `departement_code`, `pourcent_artif_2`, `commune_surface` | `scot_code` (613 vides en IDF : commune hors SCoT) | 1 commune | 1 267 communes IDF | Millésime 2021 |
| Artificialisation département | `departement_code`, `pourcent_artif_1/2` | aucun | 1 département | 8 départements IDF | 2017/2018 → 2021 |

### Profil de chaque source (fichiers IDF)

Produit par `python scripts/profil_sources.py` → `docs/qualite/profil-sources.md`.

| Source | Profil |
|---|---|
| BDIFF | 347 lignes ; 77 : 293, 91 : 39, 95 : 9, 78 : 5, 94 : 1 (75, 92, 93 absents) ; 117 communes ; 2006-07-26 → 2025-11-05 ; champs requis remplis à 100 % ; `Nature` 37,8 %, `Précision des surfaces` 97,1 %, `Décès ou bâtiments touchés` 30,5 %, nombres de décès/bâtiments 13,8 %, `Précision de la donnée` 3,2 %, `Type de peuplement` 0 % |
| MDF | 2024 : 960 lignes (8 × 120), 03/06 → 30/09 ; 2025 : 960 (8 × 120), 03/06 → 30/09 ; 2026 : 1 048 (8 × 131), 28/05 → 05/10 ; 0 doublon, 0 vide. 77 en J+1 : 2024 = 120 jours niveau 1 ; 2025 = 98 / 21 / 1 (niveaux 1 / 2 / 3) ; 2026 = 42 / 62 / 27 |
| MOS | 42 115 polygones, 1 204 communes ; `mos2025 = 1` à 100 % ; `Geo Shape` vide 305 (0,72 %) ; 77 : 20 237 polygones, 126 838 ha |
| Artificialisation commune | 1 267 communes IDF (77 : 507) ; 0 vide sur les mesures ; `scot_code` vide 613 (48,4 %) ; 176 flux négatifs |
| Artificialisation département | 8 lignes, 0 vide |

### Règles de qualité

Implémentées dans `pipeline/quality.py`, exécutées à chaque lancement ; rapport : `docs/qualite/rapport-qualite.md`.

| N° | Source | Niveau ou dimension | Sélecteur | Prédicat | Seuil (justification) | Décision |
|---|---|---|---|---|---|---|
| RQ1 | BDIFF | Complétude des champs requis + cohérence | toutes les lignes | 5 champs requis non vides, date lisible, INSEE commence par le code département | 100 % (champs de jointure ; profil : 100 %) | **Bloquer** |
| RQ2 | MDF | Complétude de la couverture + validité | 8 départements IDF × jours de publication | 1 ligne par département et par jour ; niveaux dans {1..4} | 100 % de la grille, 0 doublon (profil : 960/960, 960/960, 1 048/1 048) | **Bloquer** |
| RQ3 | BDIFF | Unicité | toutes les lignes | (Année, Numéro) unique | 100 % (profil : 347 / 347) | **Bloquer** |
| RQ4 | BDIFF | Complétude des champs facultatifs | `Nature`, précisions, impacts | taux mesuré ; aucun vide remplacé par 0 | pas de minimum (champs facultatifs) | **Tolérer** (taux publié) |
| RQ5 | MOS | Complétude de la géométrie | `Geo Shape` | géométrie présente | ≤ 1 % de vides (profil 0,72 %, arrondi au-dessus) | **Alerter** |
| RQ6 | MOS | Cohérence du périmètre de l'extrait | `mos2025` | 100 % au poste 1 « Bois ou forêts » | 100 % (D-009) | **Alerter** (le fichier aurait changé de nature) |
| RQ7 | BDIFF × artificialisation | Intégrité référentielle | codes INSEE des feux IDF | présent dans le référentiel communal | 100 % (profil : 117 / 117) | **Alerter** |
| RQ8 | BDIFF, artificialisation | Validité (bornes) | surfaces, pourcentages | surfaces ≥ 0 ; % dans [0 ; 100] ; flux négatifs autorisés | 0 hors borne (bornes physiques) | **Bloquer** |
| RQ9 | BDIFF | Cohérence interne | lignes avec les deux surfaces | surface forêt ≤ surface parcourue | 0 incohérence | **Alerter** |
| RQ10 | BDIFF × MDF | Recouvrement temporel | dates de validité J+1 / dates d'alerte | au moins une saison commune | ≥ 1 saison (profil : 2024, 2025) | **Alerter** |

Dernière exécution : toutes les règles OK (RQ4 tolérée).

Ce que ces indicateurs de qualité ne permettent pas d'affirmer : une complétude de 100 % ne prouve pas que tous les feux sont recensés, ni que les niveaux MDF sont justes, ni que les surfaces « estimées » sont exactes. Les règles détectent des problèmes de structure et de cohérence, pas la vérité terrain.

## 10. Architecture

Schéma Mermaid et modèle en étoile : `docs/architecture.md`.

| Couche | Rôle | Contenu | Outil | Questions servies |
|---|---|---|---|---|
| Sources | Ce que l'on reçoit | BDIFF, MDF 2024–2026, MOS forêts 2025, artificialisation | Exports CSV | Q1–Q4 |
| Données brutes | Conservées sans modification | `data/raw/` + empreintes SHA-256 ; MOS hors Git | Dossier + Git | Toutes (reproductibilité) |
| Données nettoyées | Types, formats, doublons, manquants | `data/clean/` : incendies, MDF harmonisée avec dates de validité, artificialisation IDF, MOS agrégé par commune ; contrôles RQ1–RQ10 | Python / pandas (`pipeline/clean.py`, `quality.py`) | Q1–Q4 |
| Données consolidées | Sources croisées au même grain | `fait_incendies` (feu + niveau MDF prévu du jour) ; `fait_jour_departement` (département × jour : niveaux J+1/J+2 + feux) ; `dim_commune` (artificialisation + forêt + feux) | `pipeline/mart.py` | Q1 (commune), Q2 (feu daté), Q3 (jour × département) |
| Données prêtes pour l'analyse | Ce que lisent les indicateurs | `data/mart/` (étoile : 2 faits, 4 dimensions) ; `kpi/resultats/` | `pipeline/kpi.py` | Q1–Q4 |
| Restitution | Ce que lit le commanditaire | Tableau de bord Power BI (5 pages), fiches d'indicateurs | Power BI Desktop (`docs/restitution-powerbi.md`) | Q1–Q4 |

Hypothèses : une chaîne locale de fichiers CSV et de scripts Python suffit au volume (moins de 50 000 lignes hors MOS). Pas de base de données ni d'outil d'orchestration : un seul point d'entrée (`run_pipeline.py`) et des tests (`tests/`). Les jointures respectent le grain (feu, commune, département × jour) et ne se font jamais sur un nom.

## 11. Contraintes

| Contrainte | Comment l'architecture la respecte |
|---|---|
| Outils gratuits uniquement | Python, pandas, pytest, Git/GitHub, Power BI Desktop (gratuit) (D-014). |
| Conserver les données brutes | `data/raw/` jamais modifié ; empreintes SHA-256 contrôlées à chaque exécution (`manifeste_raw.csv`). |
| Pouvoir retraiter sans rappeler les API | `run_pipeline.py` ne fait aucun appel réseau ; tout se recalcule depuis `data/raw/`. |
| Données incomplètes | Vides conservés (pas d'imputation), taux de remplissage publiés (RQ4), champs inutilisables écartés (`Type de peuplement`). |
| Accès à une source limité ou interrompu | Le pipeline tourne sans le MOS (dimensions forêt absentes, alerte RQ5-6) ; chaque export est daté. |
| Taille des fichiers | MOS (66 Mo) hors Git, empreinte consignée (D-013). |
| Données publiques et minimisation | Aucune donnée personnelle ; décès/bâtiments écartés de la restitution ; agrégation à la commune. |

## 12. Planning de réalisation

| Jalon | Couche | Responsable | Date | Preuve qu'il est atteint |
|---|---|---|---|---|
| Questions, sources, matrice validées | Cadrage | Cheffe de projet + responsable sources | 24/11/2026 | `docs/sources/matrice.md` et journal dans `main` |
| Spécification v1 | Cadrage | Tous | 20/11/2026 | tag `spec-v1` |
| Données brutes archivées et profilées | Brutes / qualité | Responsable qualité | 01/12/2026 | `docs/qualite/profil-sources.md` généré par `scripts/profil_sources.py` |
| Nettoyage et clés | Nettoyées | Responsable pipeline | 04/12/2026 | `pytest` : `test_cle_incendie_unique`, `test_codes_geographiques_formates`, `test_mdf_harmonise` passent |
| Consolidation au grain | Consolidées | Responsable pipeline | 07/12/2026 | `test_grain_fait_jour_departement` passe (0 doublon, 39 feux IDF comptés) ; `data/mart/` chargé |
| Indicateurs et restitution v0 | Analyse / restitution | Chaque membre sur sa question ; cheffe de projet coordonne | 09/12/2026 | `kpi/resultats/` à jour ; `.pbix` avec les 5 pages |
| Relecture, fusion, répétition | Livraison | Tous | 10–11/12/2026 | PR fusionnées ; tag `v1.0` ; démo `python run_pipeline.py` en direct |

## 13. Glossaire

Lien : `docs/glossaire.md` · Nombre de termes : à compter après relecture · Termes encore « à vérifier » : seuil officiel Météo des forêts, codes niveaux, convention J+1/J+2, type de feu F, MOS 79 postes, clé BDIFF.

Termes à vérifier / ajouter au glossaire : BDIFF, Météo des forêts, MOS, artificialisation, code INSEE, grain, clé composite, faux positif, faux négatif, sensibilité, spécificité, précision, J+1, J+2, historisation, données brutes, données consolidées.

## 14. Limites connues

- La base BDIFF reçue contient les événements selon les critères de l'export (Île-de-France, type F) et ne garantit pas l'exhaustivité de tous les départs de feu.
- Les champs descriptifs BDIFF sont très incomplets; `Type de peuplement` est entièrement vide dans l'extraction.
- L'heure de première alerte n'est pas nécessairement l'heure exacte du départ de feu; sa convention doit être documentée.
- L'archive Météo des forêts fournie ne couvre que 2024; les codes de niveaux et le seuil officiel ne sont pas documentés dans le CSV. La première analyse de Q3 est exploratoire et sépare J+1/J+2.
- Le champ MOS 2025 est uniforme (code 1) dans le fichier reçu et doit être vérifié avant analyse d'évolution.
- L'artificialisation décrit une évolution territoriale, pas un risque direct d'incendie.
- Les données de budget, moyens, coûts, plannings et interventions ne sont pas fournies; Q4 ne pourra pas produire une optimisation opérationnelle ou financière mesurée sans elles.
- Une corrélation territoriale ou temporelle ne démontre pas de causalité.
- Les résultats et recommandations doivent être validés par le commanditaire; la spécification pourra évoluer et tout changement sera inscrit dans le journal des décisions.
