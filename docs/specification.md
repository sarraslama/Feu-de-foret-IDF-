---
updated: 2026-12-07
version: v2 (remplace spec-v1 du 2026-11-20 — changements : journal D-006, D-009, D-015, D-016)
---

# Spécification — Île-de-France (focus Seine-et-Marne)

Groupe · Version du 2026-12-07

| Rôle | Membre |
|---|---|
| Cheffe de projet | Fatiha Bouhadad |
| Responsable pipeline et modèle | Sarra Slama |
| Responsable qualité et conformité | Yassmine Kenane |
| Responsable sources | Takwa Maraghni |

## 1. La décision

Le commanditaire est la direction du SDIS 77 (Seine-et-Marne), qui prépare la saison des feux 2027. La décision à éclairer : **où et quand concentrer la prévention et la surveillance, et sur quel niveau de la Météo des forêts déclencher les renforts**. Première restitution à la soutenance du 11 décembre 2026 ; les résultats descriptifs y sont séparés des recommandations, qui restent à valider par le SDIS.

## 2. Les questions retenues

Ce fichier est la référence des questions pour tout le dépôt : les autres documents citent Q1 à Q4.

| N° | Question | Décision qu'elle éclaire | Proposée par |
|---|---|---|---|
| **Q1** | Quelles sont les communes les plus touchées par les incendies en Seine-et-Marne, et qu'est-ce qui les caractérise (surface boisée, artificialisation) par rapport au reste de l'IDF ? | Liste des zones prioritaires pour la prévention et la surveillance. | Groupe (analyse de la commande collective, rédigée surtout par Fatiha Bouhadad) |
| **Q2** | À quelles périodes de l'année et à quels moments de la journée les feux sont-ils le plus souvent signalés en Seine-et-Marne ? | Calendrier et créneaux des patrouilles et guets. | Groupe (à compléter) |
| **Q3** | Quelle est l'ampleur des faux positifs et des faux négatifs de la Météo des forêts en Seine-et-Marne, selon le seuil retenu (niveau 2, 3 ou 4) ? | Choix du niveau qui déclenche les renforts ; sans décider seul d'un seuil opérationnel. | Sarra Slama |
| **Q4** | Quel ciblage (communes × mois × créneau horaire) couvre la plus grande part des feux pour le plus petit effort de surveillance ? | Scénarios d'organisation des moyens, à chiffrer avec le SDIS. | Groupe (à compléter) |

Questions écartées ou reformulées :

- Q4 initiale « Comment répartir au mieux un budget… » : **reformulée** faute de données de budget, d'effectifs et de coûts (D-015).
- Périmètre « Île-de-France » des questions de la v1 : **recentré sur le 77** avec l'IDF en comparaison (D-001).

## 3. Les sources retenues

| Source | Fiche | Localisation (URL, API, fichier) | Mode de récupération | Champs utiles | Questions servies |
|---|---|---|---|---|---|
| BDIFF — incendies recensés | `docs/sources/fiche-bdiff.md` | Extraction groupe `Incendies.csv`; source officielle BDIFF à référencer dans la fiche | Export CSV manuel, conserver l'export et ses critères | Année, Numéro, Département, Code INSEE, commune, Date de première alerte, surfaces, nature, impacts et précision | Q1, Q2, Q3, Q4 (base événementielle) |
| Météo des forêts | Fiche source à référencer dans `docs/sources/` | `BD/mdf_2024.csv` dans l'archive reçue; archive Météo-France à documenter | CSV d'archive fourni par le groupe; télécharger les millésimes suivants si disponibles | Date de publication, num_dep, nom_dep, niveau_j1, niveau_j2 | Q3; contexte Q2/Q4 si pertinent |
| MOS Île-de-France | Fiche source à référencer dans `docs/sources/` | `BD/mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv` | CSV fourni dans le ZIP | INSEE, mos2021, Poste 2021, mos2025, Poste 2025, Geo Shape, surfaces/longueurs géométriques | Q1; contexte territorial Q4 |
| Artificialisation — département | Fiche source à référencer dans `docs/sources/` | `BD/artif-departement.csv` | CSV fourni dans le ZIP | code département, nom, région, millésimes, pourcentage et surfaces artificialisées, flux | Q1, contexte Q4 |
| Artificialisation — commune | Fiche source à référencer dans `docs/sources/` | `BD/artif-commune.csv` | CSV fourni dans le ZIP | code commune, nom, département, région, millésimes, pourcentage/surfaces, flux, EPCI, SCOT | Q1, contexte Q4 |

Sources nécessaires mais non reçues / à rechercher : historique de température, humidité et autres variables météo à la granularité utile; document décrivant les codes et le seuil officiel Météo des forêts; archives météo 2025 et 2026 pour l'évaluation multiannuelle; données de budgets, effectifs, moyens engagés, plannings et missions réellement assurées pour Q4. Ces manques sont détaillés en section 5.

Sources écartées à ce stade : aucune source n'est écartée définitivement. Les données météo horaires, les budgets et les plannings ne sont pas intégrés faute de fichiers et d'accès confirmés; ils ne doivent pas être simulés.

## 4. Les sources de référence

| Donnée | Sources concernées | Source de référence | Pourquoi |
|---|---|---|---|
| Incendie recensé, date de première alerte, commune, département, surfaces et impacts | BDIFF; éventuellement autres comptes rendus futurs | BDIFF pour le référentiel historique du projet | Base événementielle retenue et export avec critères documentés. Les autres sources pourront enrichir sans remplacer les événements BDIFF. |
| Niveau de danger Météo des forêts et horizons J+1/J+2 | Archives Météo des forêts | Météo des forêts | Source dédiée à l'indice/niveau de danger. Ne pas la traiter comme un relevé météo horaire ni comme une certitude de départ de feu. |
| Code commune et rattachement départemental | BDIFF, MOS, artificialisation; référentiel INSEE à ajouter si besoin | Code INSEE; référentiel officiel INSEE à documenter | Clé de rapprochement territoriale; conserver les codes comme chaînes pour préserver les zéros initiaux. |
| Occupation du sol et classe MOS | MOS | MOS pour les classes d'occupation du sol, après contrôle de l'anomalie 2025 | Source territoriale détaillée. Les champs 2025 de l'extraction reçue doivent être vérifiés avant comparaison. |
| Artificialisation, millésimes et flux | Artificialisation commune/département | Dataset artificialisation correspondant | Mesure dédiée de l'artificialisation; ne pas confondre avec occupation du sol ou danger incendie. |

## 5. Les manques

Matrice complète : `docs/sources/matrice.md` .

| Question | Ce qui manque | Décision | Ce que la décision coûte | Journal |
|---|---|---|---|---|
| Q1 | Caractéristiques végétation/occupation, autres variables locales et vérification de l'anomalie MOS 2025 | Utiliser MOS et artificialisation comme contexte, pas comme preuve directe de causalité; contrôler MOS 2025 avant d'exploiter les changements | Analyse moins complète; risque de ne pas décrire correctement les évolutions 2021–2025 | À inscrire : décision sur MOS 2025 |
| Q2 | Température/humidité horaires; couverture et convention de l'heure de première alerte; dénominateurs et exhaustivité des déclarations | Analyse descriptive avec date de première alerte comme proxy; limiter les conclusions; obtenir documentation horaire | Ne mesure pas exactement l'heure du départ, ni l'effet météorologique; biais de déclaration possible | À inscrire : proxy horaire |
| Q3 | Archives Météo 2025/2026; définition des niveaux numériques; seuil officiel; convention de validité J+1/J+2; vérification de complétude BDIFF | Premier test sur la période commune 2024; séparer J+1 et J+2; marquer le seuil numérique comme exploratoire tant que la documentation manque | Une année et un seuil exploratoire ne permettent pas d'estimer la performance générale ni de recommander un seuil officiel | À inscrire : périmètre provisoire de Q3 |
| Q4 | Budgets, coûts, effectifs, plannings, secteurs, missions planifiées/réalisées et moyens mobilisés | Construire des scénarios descriptifs à partir des résultats territoriaux et temporels; ne pas calculer une optimisation financière sans données | Impossible de quantifier coût, efficacité ou capacité opérationnelle réelle | À inscrire : absence de données opérationnelles |

## 6. Les incohérences repérées et les transformations nécessaires

| Sources | Nature (format de date, unité, recouvrement, clé) | Exemple tiré du fichier | Transformation nécessaire |
|---|---|---|---|
| BDIFF | Métadonnées avant l'en-tête; CSV séparé par `;`; unités de surface en m² | Les 3 premières lignes sont des informations de sélection; l'en-tête commence ensuite. Les critères indiquent région Île-de-France et type F. | Importer en sautant les 3 lignes de métadonnées; garder ces métadonnées à côté de l'extraction; convertir les dates; conserver surfaces en m² et documenter toute conversion. |
| BDIFF | Identifiant `Numéro` non unique dans l'extraction | Les numéros 1422 et 4399 apparaissent chacun deux fois; 347 lignes et 345 numéros distincts | Ne pas utiliser Numéro seul comme clé. Tester la clé composite (Année, Numéro), vérifier les doublons de lignes et documenter la clé validée. |
| BDIFF | Champs très incomplets | `Type de peuplement` est vide sur 347/347 lignes; `Précision de la donnée` est vide sur 336/347; les champs décès et bâtiments touchés sont vides sur 299/347 | Conserver les champs avec indicateur de complétude; ne pas remplacer les vides par zéro; ne pas exploiter `Type de peuplement` dans cette extraction. |
| Météo des forêts | Timestamp UTC, horizon de prévision; codes de niveaux à documenter | La date commence par `2024-06-04T16:00:00Z` au niveau national; l'extrait Île-de-France couvre 120 dates de publication et 8 départements | Convertir et documenter le fuseau; distinguer date de publication et date de validité; calculer les dates cibles J+1 et J+2 séparément; valider les libellés des codes. |
| Météo des forêts | Recouvrement temporel | Le fichier fourni ne contient que 2024; la période Île-de-France va du 3 juin au 30 septembre 2024 (date de publication UTC) | Limiter le premier croisement à la période commune et demander les archives supplémentaires. |
| MOS | Grain polygonal; géométrie manquante; anomalie potentielle dans le champ 2025 | 42 115 lignes; 1 204 codes INSEE distincts; 305 `Geo Shape` vides (0,72 %). `mos2025` vaut 1 sur les 42 115 lignes, alors que `mos2021` comporte 16 codes | Conserver les polygones; traiter les géométries manquantes comme une limite pour les cartes; vérifier auprès du producteur l'uniformité de `mos2025` avant analyse d'évolution. |
| Artificialisation commune | Champs facultatifs / valeurs manquantes et flux négatifs | Sur le fichier IDF filtré, 1 267 communes; `scot_code` vide sur 613 lignes; 2 valeurs manquantes dans les variables 2021/flux; des flux négatifs existent | Conserver les flux négatifs (ils peuvent représenter une évolution calculée); ne pas imputer; documenter SCOT comme facultatif; vérifier la cause des 2 lignes manquantes. |
| Sources territoriales | Formats et référentiels de codes | BDIFF code INSEE commune et département; MOS a `insee`; artificialisation a `commune_code` et `departement_code` | Uniformiser les codes en chaînes à 5/2 caractères; contrôler la cohérence commune-département; garder le référentiel et le millésime. |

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

Lien : `docs/glossaire.md` · Nombre de termes : 27 · Termes encore « à vérifier » : Guet (définition SDIS 77), Seuil d'alerte (seuil réellement utilisé par le SDIS).

## Indicateurs

Fiches complètes : `kpi/02_fiches_indicateurs.md` ; objectifs : `kpi/01_diagnostic_objectifs.md`.

| Question | Indicateur | Formule | Grain | Période | Sources | Seuil qui déclenche une décision |
|---|---|---|---|---|---|---|
| Q3 | **I-Q3a** Taux de feux un jour sous le seuil (principal) | feux un jour de niveau J+1 < N / feux de la saison MDF | département × jour | saisons 2024–2025 | BDIFF × MDF | > 50 % : le niveau MDF ne suffit pas à décider des renforts |
| Q3 | I-Q3b Part des jours en alerte sans feu (contrepoids) | jours ≥ N sans feu / jours ≥ N | département × jour | 2024–2025 | BDIFF × MDF | > 80 % : ne pas abaisser N |
| Q1 | I-Q1 Part des feux dans les K communes prioritaires | feux dans le top K / feux du 77 | commune | 2006–2025 | BDIFF, MOS, artificialisation | ≥ 70 % avec K ≤ 10 : cibler ces communes |
| Q2 | I-Q2 Part des feux dans la fenêtre mois × créneau | feux dans la fenêtre / feux du 77 | feu | 2006–2025 | BDIFF | ≥ 75 % : fenêtre de surveillance renforcée |
| Q4 | I-Q4 Couverture d'un scénario / effort en temps | feux couverts / feux ; (mois/12) × (heures/24) | feu | 2006–2025 | BDIFF | scénario retenu si couverture ≥ 3 × effort |

Indicateur souhaité mais impossible : coût par feu évité (aucun budget ni coût, D-015) → on publie l'effort en temps et on demande les coûts au SDIS.

## Restitution

| Indicateur | Lecteur | Décision qu'il éclaire | Forme | Ce qu'elle laisse invisible |
|---|---|---|---|---|
| I-Q3a + I-Q3b | Direction SDIS 77 | Niveau MDF de déclenchement | Deux cartes KPI côte à côte + segment de seuil + volume de feux | Feux hors saison MDF, feux non recensés |
| I-Q1 | Chefs de centre | Zones de prévention | Carte des communes + barres top 10 | Fréquentation, accès, type de végétation |
| I-Q2 | Chefs de centre | Calendrier des patrouilles | Colonnes par mois et par heure | Heure réelle de départ |
| I-Q4 | Direction | Scénario de moyens | Nuage effort / couverture | Coûts, effectifs |

## 14. Limites connues

- La BDIFF recense les feux selon les critères de l'export (IDF, type F) ; elle ne garantit pas l'exhaustivité des départs de feu ni des interventions du SDIS.
- Q3 repose sur deux saisons (2024–2025) et 36 feux en Seine-et-Marne ; en 2024 le 77 est resté au niveau 1 tous les jours. Les taux sont des ordres de grandeur, pas une performance établie de l'indice.
- 36 % des feux du 77 ont lieu hors de la saison MDF : l'indice ne peut rien en dire.
- L'indice est départemental ; les feux du 77 sont concentrés sur la forêt de Fontainebleau.
- L'heure de première alerte n'est pas l'heure de départ du feu.
- Le MOS reçu ne contient que les forêts 2025 : pas de mesure de la déforestation ni des autres usages du sol.
- L'artificialisation décrit le territoire, pas un risque de feu.
- Sans budget, coûts ni effectifs, Q4 donne des scénarios de couverture, pas une allocation optimale.
- Corrélation ne veut pas dire causalité ; les recommandations doivent être validées par le SDIS 77.
