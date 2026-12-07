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

| Champ | Source | Question qui le justifie | Décision (garder, pseudonymiser, écarter) | Technique |
|---|---|---|---|---|
| Numéro de l'événement, année, date | BDIFF | Q1, Q2, Q3, Q4 | Garder | Données d'événements; nécessaires à l'historique, aux agrégations et au rapprochement temporel. |
| Département, code INSEE, commune | BDIFF, MOS, artificialisation | Q1–Q4 selon analyses | Garder | Codes géographiques; utiliser les agrégations départementales/communales pour les restitutions. |
| Surfaces, nature, impacts et précision | BDIFF | Q1, Q4 | Garder si utile; écarter du modèle les champs non pertinents | Minimisation par question; ne pas remplacer les valeurs manquantes par zéro. |
| Niveaux Météo des forêts | Météo des forêts | Q3, éventuellement Q2/Q4 | Garder | Indice public et nécessaire au croisement; documenter l'horizon. |
| Classes MOS, géométrie et artificialisation | MOS, artificialisation | Q1, contexte Q4 | Garder les champs justifiés; limiter la géométrie à l'analyse spatiale | Géométries volumineuses; privilégier agrégats territoriaux pour la restitution. |
| Données nominatives d'agents, plannings individuels ou dossiers personnels | Non reçus; potentiels futurs pour Q4 | Q4 | Écarter les données nominatives; demander des données agrégées par équipe/misson si possible | Minimisation; agrégation et accès restreint si une source opérationnelle devait être obtenue. |

Risque de ré-identification par croisement : les données reçues sont des données publiques territoriales et d'événements, sans nom de personne. Le croisement commune-date et les géométries détaillées peuvent rendre un événement localisable; la restitution doit privilégier les agrégats nécessaires à la décision et ne pas ajouter d'informations personnelles. Aucun fichier individuel d'agent n'est demandé pour le périmètre actuel.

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

Pour chaque source retenue, ce que l'on exige :

| Source | Champs requis | Champs pouvant être vides (raison) | Clé et grain | Référentiel attendu | Période attendue |
|---|---|---|---|---|---|
| BDIFF | Année, Numéro, département, code INSEE, date première alerte; surfaces si analyse de surface | Précision, type de peuplement, nature, impacts et certaines surfaces selon les formulaires/événements; vides à distinguer de zéro | Événement; clé composite à valider, candidat `Année + Numéro` | Codes départements et communes INSEE; type de feu du filtre d'export à documenter | Extraction 2006–2025; fenêtre commune à préciser selon chaque source |
| Météo des forêts | Timestamp/date, num_dep, niveaux J+1 et J+2, nom département si contrôle | Aucun champ clé attendu vide | Département × date de publication; une ligne par couple | Codes département INSEE à 2 caractères; libellés des niveaux à documenter | Archive 2024 reçue; 2025/2026 à demander |
| MOS | INSEE, classes 2021/2025, géométrie si spatial | Geo Shape peut être vide (305 observés); valeurs non spatiales restent exploitables selon besoin | Polygone d'occupation du sol; plusieurs lignes par commune possibles | Code INSEE commune; nomenclature MOS 79 postes annoncée dans le nom du fichier, à vérifier | Millésimes 2021 et 2025 |
| Artificialisation département | Code département, millésimes, pourcentage et surface | Aucune valeur manquante observée dans le fichier départemental | Département × millésime / comparaison | Codes département; région | Millésimes 2018 et 2021 dans le fichier |
| Artificialisation commune | Code commune, département, millésimes et mesures | SCOT facultatif (613 vides en IDF); 2 lignes ont des valeurs 2021/flux manquantes; autres champs facultatifs selon source | Commune × millésime / comparaison | Codes INSEE commune/département, EPCI/SCOT si disponibles | Millésimes 2018 et 2021 dans le fichier |

### Profil de chaque source (extraction régionale)

| Source / filtre | Profil calculé | Fichier ou requête |
|---|---|---|
| BDIFF — extraction IDF type F, 2006–2025 | 347 lignes; 8 départements ciblés mais événements présents dans 5 départements (77: 293, 91: 39, 95: 9, 78: 5, 94: 1); 345 Numéro distincts; 0 doublon de ligne; 0 valeur manquante sur Année, Numéro, Département, Code INSEE et Date de première alerte; Type de peuplement vide 347/347; précision donnée vide 336/347; champs décès/bâtiments touchés vides 299/347 | `Incendies.csv`; import `read_csv(sep=";", skiprows=3)` |
| Météo des forêts — départements IDF | 960 lignes = 8 départements × 120 dates; du 2024-06-03 16:00 UTC au 2024-09-30 16:00 UTC; 0 doublon; aucun champ vide; J+1 : code 1 sur 958 lignes, code 2 sur 2; J+2 : code 1 sur 959, code 2 sur 1 | `BD/mdf_2024.csv`; import CSV séparateur virgule, filtre num_dep sur 75/77/78/91/92/93/94/95 |
| MOS — source régionale | 42 115 lignes; 1 204 codes INSEE distincts; `Geo Shape` vide 305/42 115 (0,72 %); `mos2021` 16 codes; `mos2025` code 1 sur 42 115 lignes | `BD/mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv`; import `sep=";"` |
| Artificialisation département — IDF | 8 lignes (8 départements); 0 champ vide | `BD/artif-departement.csv`; filtre département IDF |
| Artificialisation commune — IDF | 1 267 communes; `scot_code` vide 613/1 267 (48,38 %); 2 lignes ont des valeurs 2021/flux manquantes; valeurs de flux négatives observées et à conserver/contrôler | `BD/artif-commune.csv`; filtre département IDF |

Le profil a été produit à partir des fichiers joints à la conversation (BD.zip et Incendies.csv), en filtrant l'Île-de-France. Le script de profilage reproductible doit être ajouté au dépôt (chemin à décider, par exemple `scripts/profil_sources.py`) et exécuté sur les copies brutes archivées.

### Règles de qualité

| N° | Source | Niveau ou dimension | Sélecteur | Prédicat | Seuil (et sa justification) | Décision (bloquer, alerter, tolérer) |
|---|---|---|---|---|---|
| RQ1 | BDIFF | Complétude clé et dates | Toutes les lignes de l'extraction | Année, Numéro, Département, Code INSEE et Date de première alerte non nuls; date parseable; code département cohérent avec les 2 premiers chiffres du code INSEE | 100 % attendu pour les champs de jointure; observé 100 % dans le profil reçu | Bloquer le chargement analytique si une clé/date invalide; sinon passer |
| RQ2 | Météo des forêts | Complétude / couverture | Fichier filtré sur les 8 départements IDF | Tous les 8 départements × dates attendues présents; niveaux J+1/J+2 non nuls; pas de doublon département-date | 100 % attendu sur la grille couverte; observé 960/960, sans vide ni doublon | Bloquer une période incomplète ou un doublon non résolu; sinon passer |
| RQ3 | BDIFF | Unicité | Toutes les lignes | La clé candidate `Année + Numéro` est unique; aucun doublon exact | 100 % d'unicité attendu; Numéro seul n'est pas unique (345 valeurs distinctes pour 347 lignes) | Alerter et bloquer la validation de clé jusqu'à test de la clé composite |
| RQ4 | BDIFF | Complétude de champs descriptifs | Type de peuplement, précision, impacts | Mesurer le taux de vide; conserver un indicateur de complétude; ne pas imputer zéro | Seuil de référence tiré du profil : Type de peuplement 0 % rempli et précision 3,17 % remplie; champs impacts 13,83 % remplis. Ces champs ne peuvent pas être requis pour l'analyse générale | Tolérer comme champs facultatifs; écarter Type de peuplement de l'analyse tant que vide |
| RQ5 | MOS | Complétude géométrie | `Geo Shape` sur toutes les lignes | Géométrie absente quantifiée et isolée; classes et INSEE disponibles | 305/42 115 = 0,72 % observé; seuil d'alerte proposé 1 % (arrondi au-dessus du profil de référence, à réviser si la source change) | Alerter si >1 %; tolérer les lignes sans géométrie pour les analyses non spatiales; exclure du calcul spatial |
| RQ6 | MOS | Cohérence / variation de classe | `mos2025` et `Poste 2025` | Vérifier diversité des codes et correspondance code-libellé; investiguer si une classe unique est présente | Profil reçu : code 1 et libellé « Bois ou forêts » pour 100 % des 42 115 lignes alors que 2021 comporte 16 codes. Pas de seuil normal, anomalie bloquante pour toute analyse d'évolution avant validation du producteur | Bloquer l'analyse de changement 2021–2025; alerter et demander validation du fichier |
| RQ7 | Artificialisation commune | Complétude facultative | `scot_code` et mesures 2021/flux | Vides de SCOT signalés; contrôler les deux lignes avec métriques 2021/flux manquantes | SCOT 48,38 % vide dans l'extrait IDF; champ facultatif selon la disponibilité. 2 valeurs manquantes sur mesures : à corriger ou documenter avant KPI de flux | Tolérer SCOT manquant; alerter sur les 2 valeurs manquantes; ne pas imputer automatiquement |
| RQ8 | Sources territoriales | Validité des valeurs / unité | Surfaces, pourcentages et flux | Surfaces ≥0; pourcentages dans [0,100]; flux peuvent être négatifs et doivent être conservés | Bornes physiques; flux négatifs ne sont pas invalides en soi (variation entre millésimes) | Bloquer valeur hors borne; tolérer flux négatifs après validation de leur sens |

Ce que ces indicateurs de qualité ne permettent pas d'affirmer : une complétude élevée ne prouve ni l'exhaustivité des incendies déclarés, ni l'exactitude du danger météo, ni la précision des géométries ou classes. Les contrôles identifient des anomalies de structure et de cohérence, pas la vérité terrain.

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
| Outils gratuits uniquement | Privilégier Python, pandas, Jupyter et un outil de visualisation gratuit; choix définitif à valider en groupe. |
| Conserver les données brutes | Répertoire raw/ ou stockage versionné séparé; aucune modification des fichiers sources. |
| Pouvoir retraiter sans rappeler les API | Scripts locaux alimentés par les archives; journaliser les paramètres et versions. |
| Données incomplètes | Profil de qualité, champs facultatifs, indicateurs de complétude, exclusion justifiée des lignes/champs inutilisables. |
| Accès à une source limité ou interrompu | Conserver l'export, la date de récupération, l'URL/fiche et les critères; signaler l'absence de nouveaux millésimes. |
| Taille des fichiers / dépôt Git | Les gros fichiers (MOS ~66 Mo, données brutes) peuvent être conservés hors Git ou dans un stockage convenu; le dépôt doit contenir la documentation, scripts et échantillons/agrégats nécessaires. Décision à consigner. |
| Données publiques et minimisation | Pas de données personnelles; pour des données opérationnelles futures, préférer les agrégats équipes/missions et restreindre l'accès si nécessaire. |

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
