# Glossaire — Île-de-France / Seine-et-Marne

Dernière mise à jour : 2026-12-07

Une section par terme, dans l'ordre alphabétique. Un terme n'est jamais supprimé : il passe au statut « obsolète » avec la raison et la date. Les décisions citées renvoient à `docs/journal-des-decisions.md`.

> Les entrées de la v0 (19/11) avaient pour auteur « Prénom Nom » : le groupe doit indiquer qui les a proposées.

## Artificialisation des sols

- **Définition :** transformation d'un sol naturel, agricole ou forestier en espace bâti, revêtu ou aménagé, mesurée en surface ou en part du territoire.
- **Sources et colonnes :** `artif-commune.csv` (`pourcent_artif_1`, `pourcent_artif_2`, `flux_surface_1_2`, `commune_surface`) ; `artif-departement.csv` (mêmes mesures par département).
- **Divergences :** millésimes 2017 → 2021 en Seine-et-Marne, 2018 → 2021 dans les autres départements d'IDF ; le MOS reçu ne décrit que les forêts et ne mesure donc pas l'artificialisation.
- **Règle retenue :** millésime 2021 pour les comparaisons statiques ; flux 1 → 2 pour l'évolution, conservé même négatif (D-016).
- **Unité ou granularité :** % ou m² ; commune ou département, par couple de millésimes.
- **Exemple :** Seine-et-Marne : 11,80 % en 2017, 12,04 % en 2021 (+0,24 point).
- **Statut :** validé
- **Origine de la définition :** données d'artificialisation des sols, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## BDIFF

- **Définition :** base nationale qui recense les incendies de forêts déclarés en France ; c'est notre liste de référence des feux.
- **Sources et colonnes :** `Incendies.csv` (export filtré : Île-de-France, type de feu F, jusqu'au 31/12/2025).
- **Divergences :** une partie des fiches vient d'un ancien formulaire ; 11 lignes sont « partielles ou non valides ».
- **Règle retenue :** source de référence pour tout « incendie recensé » (spécification, section 4).
- **Unité ou granularité :** un incendie.
- **Exemple :** incendie 2025 à Fontainebleau (77186) le 16/05/2025 à 14h11, 30 000 m² parcourus.
- **Statut :** validé
- **Origine de la définition :** métadonnées de l'export BDIFF
- **Ajouté par :** Sarra Slama, 2026-12-07

## Clé d'un incendie

- **Définition :** identifiant qui permet de désigner un incendie sans ambiguïté.
- **Sources et colonnes :** `Incendies.csv` (`Année`, `Numéro`) → `id_incendie` dans le modèle.
- **Divergences :** `Numéro` seul n'est pas unique (1422 et 4399 apparaissent deux fois, sur des années différentes).
- **Règle retenue :** Année + Numéro (D-008), contrôlé par la règle RQ3.
- **Unité ou granularité :** un incendie.
- **Exemple :** `2015-1422` (Recloses) et `2020-1422` (Buthiers) sont deux feux différents.
- **Statut :** validé
- **Origine de la définition :** décision du groupe, vérifiée dans le fichier
- **Ajouté par :** Sarra Slama, 2026-12-07

## Commune

- **Définition :** plus petite collectivité territoriale, identifiée par un code INSEE unique.
- **Sources et colonnes :** `Incendies.csv` (`Code INSEE`, `Nom de la commune`) ; MOS (`insee`) ; `artif-commune.csv` (`commune_code`, `nom`).
- **Divergences :** le nom de colonne change selon la source ; le code peut être lu comme un nombre et perdre son zéro initial.
- **Règle retenue :** code INSEE en texte sur 5 caractères avant toute jointure ; jamais de jointure sur le nom (D-002). Référentiel communal : `artif-commune.csv` (RQ7).
- **Unité ou granularité :** une commune.
- **Exemple :** Fontainebleau = `77186` dans les trois sources.
- **Statut :** validé
- **Origine de la définition :** codification INSEE, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## Communes témoins (groupe de comparaison)

- **Définition :** communes non concernées par le pilote mais comparables, dont l'évolution sert à isoler l'effet du pilote.
- **Sources et colonnes :** `pipeline/roi.py` (`communes_temoins`), `kpi/resultats/roi_exposition_creneau_77.csv`.
- **Divergences :** choisir les témoins après avoir vu les résultats fausse la comparaison.
- **Règle retenue :** les 9 communes classées 2 à 10 dans le 77 (nombre de feux 2012-2025), liste figée avant 2027 (D-020).
- **Unité ou granularité :** commune × saison.
- **Exemple :** Nemours, Noisy-sur-École, Larchant… ; corrélation des feux annuels avec Fontainebleau : 0,72.
- **Statut :** validé
- **Origine de la définition :** cours KPI, séance 3
- **Ajouté par :** Sarra Slama, 2026-12-10

## Couches de données (brutes, nettoyées, consolidées, prêtes pour l'analyse)

- **Définition :** étapes successives du pipeline : les fichiers tels que reçus (brutes), corrigés dans leurs formats (nettoyées), croisés au même grain (consolidées), puis organisés pour les indicateurs (prêtes pour l'analyse).
- **Sources et colonnes :** `data/raw/`, `data/clean/`, `data/mart/`.
- **Divergences :** aucune.
- **Règle retenue :** une donnée brute n'est jamais modifiée ; tout est recalculable par `python run_pipeline.py`.
- **Unité ou granularité :** fichier / table.
- **Exemple :** `Incendies.csv` (brut) → `data/clean/incendies.csv` → `data/mart/fait_incendies.csv`.
- **Statut :** validé
- **Origine de la définition :** cours de modélisation, décision du groupe
- **Ajouté par :** Sarra Slama, 2026-12-07

## Créneau du pilote

- **Définition :** période surveillée par le pilote 2027 : avril à août, première alerte entre 12 h et 18 h, mercredis et dimanches.
- **Sources et colonnes :** `fait_incendies` (`mois`, `heure`, `jour_semaine`) ; `pipeline/roi.py`.
- **Divergences :** l'heure de première alerte n'est pas l'heure de départ du feu.
- **Règle retenue :** 18 h exclue ; `jour_semaine` 2 = mercredi, 6 = dimanche.
- **Unité ou granularité :** feu.
- **Exemple :** Fontainebleau, 2012-2025 : 26 feux dans le créneau, 1,86 par saison.
- **Statut :** validé
- **Origine de la définition :** méthodologie du projet
- **Ajouté par :** Sarra Slama, 2026-12-10

## Danger élevé (Météo des forêts)

- **Définition :** niveau 3 (orange) de la Météo des forêts : conditions favorables à l'éclosion et à la propagation des feux. « Très élevé » = niveau 4 (rouge).
- **Sources et colonnes :** `mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv` (`niveau_j1`, `niveau_j2`).
- **Divergences :** les fichiers ne contiennent que des codes 1 à 4 ; à l'oral, « danger élevé » peut désigner le niveau 2, 3 ou 4.
- **Règle retenue :** danger élevé = niveau ≥ 3 ; toujours citer le numéro du niveau et l'horizon (D-003).
- **Unité ou granularité :** niveau ordinal ; département × jour.
- **Exemple :** Seine-et-Marne : un seul jour au niveau 3 en 2025 ; 27 bulletins au niveau 3 (J+1) en 2026.
- **Statut :** validé (passe de « à vérifier » à « validé » le 2026-12-07)
- **Origine de la définition :** documentation Météo-France (« Archives de la Météo des forêts », data.gouv.fr)
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## Date de première alerte

- **Définition :** date et heure auxquelles le feu est signalé pour la première fois.
- **Sources et colonnes :** `Incendies.csv` (`Date de première alerte`).
- **Divergences :** heure locale sans fuseau, alors que la MDF est en UTC ; ce n'est pas l'heure réelle de départ du feu.
- **Règle retenue :** valeur brute conservée ; interprétée en heure de Paris (D-004) ; utilisée comme proxy de l'heure de départ (D-011).
- **Unité ou granularité :** horodatage ; un incendie.
- **Exemple :** `2012-03-26 17:42:00` à Roissy-en-Brie (77390).
- **Statut :** validé
- **Origine de la définition :** historique des incendies, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## Délai de retour

- **Définition :** première période où le cumul des flux nets (bénéfices − coûts) devient positif.
- **Sources et colonnes :** `kpi/resultats/roi_echeancier_central.csv`.
- **Divergences :** ne pas le confondre avec l'horizon, qui est la période de calcul du ROI.
- **Règle retenue :** calculé saison par saison sur l'horizon 2027-2029.
- **Unité ou granularité :** saison.
- **Exemple :** pilote central : jamais atteint sur 2027-2029 (cumul −60 178 €).
- **Statut :** validé
- **Origine de la définition :** cours KPI, séance 4
- **Ajouté par :** Sarra Slama, 2026-12-10

## Département

- **Définition :** circonscription administrative ; maille des bulletins Météo des forêts et du SDIS.
- **Sources et colonnes :** `Incendies.csv` (`Département`) ; MDF (`num_dep`, `nom_dep` / `dep_nom`) ; artificialisation (`departement_code`).
- **Divergences :** `dep_nom` en 2025 ; zéro initial seulement en 2026 ; séparateur `,` puis `;` ; le territoire d'un SDIS coïncide ici avec le département 77.
- **Règle retenue :** code en texte sur 2 caractères (D-005).
- **Unité ou granularité :** un département.
- **Exemple :** `77` = Seine-et-Marne dans toutes les sources.
- **Statut :** validé
- **Origine de la définition :** documentation des jeux de données, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## Faux négatif (alerte incendie)

- **Définition :** jour où au moins un feu est recensé dans le département alors que la Météo des forêts prévoyait un niveau inférieur au seuil d'alerte.
- **Sources et colonnes :** `fait_jour_departement` (`niveau_prevu_j1`, `niveau_prevu_j2`, `feu_recense`).
- **Divergences :** dépend du seuil, de l'horizon (J+1 / J+2) et de la date retenue pour le feu ; un feu d'origine humaine un jour de danger faible n'est pas forcément une erreur de l'indice.
- **Règle retenue :** calculé seulement sur les jours couverts par la MDF et évaluables (2024–2025), pour N = 2, 3, 4 fixés d'avance (D-006, D-007, D-017).
- **Unité ou granularité :** département × jour.
- **Exemple :** 77, 2025, J+1, N = 3 : les 24 jours avec feu étaient sous le seuil (24 faux négatifs).
- **Statut :** validé
- **Origine de la définition :** méthodologie du projet
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19 ; règle complétée par Sarra Slama, 2026-12-07

## Faux positif (alerte incendie)

- **Définition :** jour où le niveau prévu atteint le seuil d'alerte sans qu'aucun feu ne soit recensé dans le département.
- **Sources et colonnes :** `fait_jour_departement` (`niveau_prevu_j1`, `feu_recense`).
- **Divergences :** un jour « sans feu » dans la BDIFF peut avoir eu un petit feu non enregistré ; une alerte sans feu peut aussi signifier que la prévention a fonctionné.
- **Règle retenue :** présenté en nombre et en part des jours en alerte (D-007).
- **Unité ou granularité :** département × jour.
- **Exemple :** 77, 2025, J+1, N = 2 : 16 des 22 jours en alerte sans feu recensé (72,7 %).
- **Statut :** validé
- **Origine de la définition :** méthodologie du projet
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19 ; règle complétée par Sarra Slama, 2026-12-07

## Feu de forêt

- **Définition :** incendie recensé dans la BDIFF sous le filtre « Type de feu : F » ; dans ce projet, « feu », « incendie » et « départ de feu » désignent cet événement.
- **Sources et colonnes :** `Incendies.csv` (toutes colonnes, en-tête « Type de feu : F »).
- **Divergences :** la direction parle de départs de feu, d'autres sources d'interventions ; nous n'avons pas les interventions du SDIS.
- **Règle retenue :** un feu = une ligne BDIFF identifiée par sa clé (D-008) ; lignes partielles conservées et signalées.
- **Unité ou granularité :** un incendie.
- **Exemple :** `2012-592`, Noisiel (77337), 28/03/2012, 1 ha.
- **Statut :** validé
- **Origine de la définition :** métadonnées BDIFF, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## Grain

- **Définition :** ce que représente une ligne d'une table.
- **Sources et colonnes :** toutes les tables du modèle.
- **Divergences :** BDIFF = un incendie ; MDF = un département × un bulletin ; MOS = un polygone ; artificialisation = une commune.
- **Règle retenue :** on ne croise deux tables qu'après les avoir ramenées au même grain (spécification, section 10).
- **Unité ou granularité :** —
- **Exemple :** `fait_jour_departement` : une ligne = un département × un jour de validité.
- **Statut :** validé
- **Origine de la définition :** cours de modélisation
- **Ajouté par :** Sarra Slama, 2026-12-07

## Guet

- **Définition :** surveillance d'un territoire (poste fixe ou patrouille) pour détecter vite un départ de feu.
- **Sources et colonnes :** aucune source reçue.
- **Divergences :** peut désigner une activité ou un dispositif.
- **Règle retenue :** hors des données ; intervient dans Q4 comme levier d'action.
- **Unité ou granularité :** —
- **Exemple :** —
- **Statut :** à vérifier (définition SDIS 77 à obtenir)
- **Origine de la définition :** analyse de la commande
- **Ajouté par :** Sarra Slama, 2026-11-16

## Horizon J+1 / J+2

- **Définition :** jour pour lequel une prévision Météo des forêts est valable : J+1 = lendemain de la publication, J+2 = surlendemain.
- **Sources et colonnes :** MDF (`date`, `niveau_j1`, `niveau_j2`) → `date_validite_j1`, `date_validite_j2`.
- **Divergences :** la colonne `date` est la date de publication (vers 17 h), pas la date de validité.
- **Règle retenue :** J+1 et J+2 analysés séparément ; date de validité = jour de publication (heure de Paris) + 1 ou + 2.
- **Unité ou granularité :** jour.
- **Exemple :** bulletin du 03/06/2025 → J+1 = 04/06/2025, J+2 = 05/06/2025.
- **Statut :** validé
- **Origine de la définition :** documentation Météo-France
- **Ajouté par :** Sarra Slama, 2026-12-07

## Hypothèse critique

- **Définition :** paramètre au statut « hypothèse » dont la plus petite variation fait basculer la décision.
- **Sources et colonnes :** `kpi/resultats/roi_sensibilite.csv`.
- **Divergences :** c'est presque toujours un bénéfice, donc le chiffre le moins sourcé.
- **Règle retenue :** un paramètre varie à la fois, depuis le scénario central.
- **Unité ou granularité :** selon le paramètre.
- **Exemple :** valeur d'un feu évité : le ROI devient positif au-delà d'environ 114 k€ par feu.
- **Statut :** validé
- **Origine de la définition :** cours KPI, séance 4
- **Ajouté par :** Sarra Slama, 2026-12-10

## Indice

- **Définition :** valeur calculée qui résume un niveau de danger ; il ne prédit pas qu'un feu va se produire.
- **Sources et colonnes :** MDF (`niveau_j1`, `niveau_j2`).
- **Divergences :** dans la commande, « indice » et « niveau » sont employés l'un pour l'autre.
- **Règle retenue :** on parle de « niveau de danger » (1 à 4).
- **Unité ou granularité :** niveau ordinal.
- **Exemple :** niveau 2 (modéré).
- **Statut :** validé
- **Origine de la définition :** analyse de la commande, documentation Météo-France
- **Ajouté par :** Sarra Slama, 2026-11-16

## Météo des forêts

- **Définition :** carte publiée chaque jour vers 17 h par Météo-France pendant la saison des feux, qui donne pour chaque département un niveau de danger de 1 à 4 pour le lendemain et le surlendemain.
- **Sources et colonnes :** `mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv`.
- **Divergences :** ce n'est ni une vigilance météo, ni un relevé observé, ni une alerte opérationnelle.
- **Règle retenue :** source de référence pour le niveau de danger (spécification, section 4).
- **Unité ou granularité :** département × jour.
- **Exemple :** saison 2026 du 28/05 au 05/10 (bulletins).
- **Statut :** validé
- **Origine de la définition :** documentation Météo-France
- **Ajouté par :** Sarra Slama, 2026-12-07

## Occupation du sol (MOS)

- **Définition :** description de ce qui couvre le sol (bois, cultures, bâti…) à une date donnée.
- **Sources et colonnes :** MOS (`mos2021`, `Poste 2021`, `mos2025`, `Poste 2025`, `insee`, `st_area_sh`, `Geo Shape`).
- **Divergences :** le fichier annonce 79 postes, mais l'extrait reçu ne contient que les polygones « Bois ou forêts » en 2025.
- **Règle retenue :** utilisé pour la surface boisée 2025 par commune ; pas d'analyse des pertes de forêt (D-009).
- **Unité ou granularité :** polygone (m², converti en ha).
- **Exemple :** polygone `insee = 78029`, poste « Bois ou forêts », 1 840,86 m².
- **Statut :** validé
- **Origine de la définition :** données MOS IDF, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## G1 — Jours signalés sans feu recensé

- **Définition :** parmi les jours-départements où le niveau prévu atteint le seuil N, part de ceux où aucun feu n'est recensé. Garde-fou de I1.
- **Sources et colonnes :** `kpi/resultats/q3_confusion_77.csv` (`G1_jours_signales_sans_feu_pct`).
- **Divergences :** voir « Faux positif ».
- **Règle retenue :** FP / (VP + FP) ; non calculable si aucun jour n'est signalé.
- **Unité ou granularité :** % ; département × saison.
- **Exemple :** 77, 2025, J+1, N = 2 : 72,7 %.
- **Statut :** validé
- **Origine de la définition :** jeu d'indicateurs collectif (`kpi/01_diagnostic_objectifs.md`)
- **Ajouté par :** Sarra Slama, 2026-12-07

## Plafond du bénéfice

- **Définition :** bénéfice obtenu si le pilote évitait tous les feux historiques du créneau (effet = 100 %).
- **Sources et colonnes :** `kpi/resultats/roi_plafond.csv`.
- **Divergences :** un plafond n'est pas une prévision.
- **Règle retenue :** calculé sur la couche nettoyée, référence 2012-2025.
- **Unité ou granularité :** € ; feux ; hectares, sur l'horizon.
- **Exemple :** 5,6 feux et 3,3 ha sur 3 saisons, soit 31 318 € au scénario central.
- **Statut :** validé
- **Origine de la définition :** cours KPI, séance 4
- **Ajouté par :** Sarra Slama, 2026-12-10

## ROI prévisionnel

- **Définition :** rapport (bénéfices − coûts) / coûts d'une recommandation non encore mise en œuvre, sur un horizon écrit.
- **Sources et colonnes :** `pipeline/roi.py`, `kpi/05_dossier_roi.md`.
- **Divergences :** un ROI sans horizon ni statut des chiffres n'est pas interprétable.
- **Règle retenue :** horizon de 3 saisons ; chaque chiffre est sourcé, calculé ou hypothèse (D-023).
- **Unité ou granularité :** %.
- **Exemple :** pilote de Fontainebleau, scénario central : −95 %.
- **Statut :** validé
- **Origine de la définition :** cours KPI, séance 4
- **Ajouté par :** Sarra Slama, 2026-12-10

## Saison MDF

- **Définition :** période où la Météo des forêts est publiée (début juin à fin septembre ; 28 mai – 30 septembre en 2026).
- **Sources et colonnes :** MDF (`date`).
- **Divergences :** les feux du 77 ont aussi lieu au printemps (89 feux entre mars et mai sur 293).
- **Règle retenue :** les indicateurs Q3 ne portent que sur la saison MDF (D-017).
- **Unité ou granularité :** jour.
- **Exemple :** 2025 : bulletins du 03/06 au 30/09.
- **Statut :** validé
- **Origine de la définition :** documentation Météo-France, fichiers MDF
- **Ajouté par :** Sarra Slama, 2026-12-07

## Scénario de ciblage

- **Définition :** combinaison de communes, de mois et de créneaux horaires où concentrer la surveillance ; on mesure la part des feux passés qu'elle aurait couverts.
- **Sources et colonnes :** `kpi/resultats/q4_scenarios_ciblage_77.csv`.
- **Divergences :** ce n'est pas une allocation budgétaire (aucune donnée de coûts, D-015).
- **Règle retenue :** part des feux couverts comparée à l'effort en temps (mois × heures).
- **Unité ou granularité :** % des feux du 77, 2006–2025.
- **Exemple :** toutes communes, mars–septembre, 10h–20h : 75,8 % des feux pour 24,3 % du temps.
- **Statut :** proposé (à valider avec le SDIS)
- **Origine de la définition :** décision du groupe
- **Ajouté par :** Sarra Slama, 2026-12-07

## SDIS

- **Définition :** service départemental d'incendie et de secours ; ici le SDIS 77, commanditaire.
- **Sources et colonnes :** aucune source de données SDIS reçue.
- **Divergences :** son territoire d'intervention correspond au département 77.
- **Règle retenue :** périmètre prioritaire = 77 (D-001).
- **Unité ou granularité :** département.
- **Exemple :** SDIS 77 (Seine-et-Marne).
- **Statut :** validé
- **Origine de la définition :** code général des collectivités territoriales, analyse de la commande
- **Ajouté par :** Sarra Slama, 2026-11-16

## Sensibilité et spécificité

- **Définition :** sensibilité = part des jours avec feu qui étaient en alerte ; spécificité = part des jours sans feu qui n'étaient pas en alerte.
- **Sources et colonnes :** `kpi/resultats/q3_confusion_*.csv`.
- **Divergences :** calculées sur les jours, pas sur les feux.
- **Règle retenue :** VP / (VP + FN) et VN / (VN + FP).
- **Unité ou granularité :** % ; département × saison.
- **Exemple :** 77, 2025, J+1, N = 2 : sensibilité 25 %, spécificité 83,3 %.
- **Statut :** validé
- **Origine de la définition :** statistique (matrice de confusion)
- **Ajouté par :** Sarra Slama, 2026-12-07

## Seuil d'alerte

- **Définition :** niveau de danger N à partir duquel on considère qu'un jour est « en alerte ».
- **Sources et colonnes :** paramètre `SEUILS_TESTES` dans `pipeline/config.py`.
- **Divergences :** le seuil utilisé aujourd'hui par le SDIS 77 n'est pas documenté.
- **Règle retenue :** N = 2, 3, 4 testés ; référence N = 3 ; fixés avant de voir les résultats (D-007).
- **Unité ou granularité :** niveau 1 à 4.
- **Exemple :** N = 3 : jour en alerte si niveau orange ou rouge.
- **Statut :** à vérifier (seuil réellement utilisé par le SDIS)
- **Origine de la définition :** décision du groupe
- **Ajouté par :** Sarra Slama, 2026-12-07

## Surface boisée 2025

- **Définition :** surface couverte par des bois ou forêts dans une commune en 2025.
- **Sources et colonnes :** MOS (`st_area_sh`, `insee`) → `dim_commune.surface_foret_2025_ha`, `part_foret_2025_pct`.
- **Divergences :** la surface communale vient d'une autre source (`commune_surface`, artificialisation).
- **Règle retenue :** somme des polygones par commune, en ha (D-009).
- **Unité ou granularité :** ha ; commune.
- **Exemple :** Fontainebleau : 14 369 ha, soit 83,4 % de la commune.
- **Statut :** validé
- **Origine de la définition :** décision du groupe
- **Ajouté par :** Sarra Slama, 2026-12-07

## Surface parcourue

- **Définition :** surface totale touchée par un feu, détaillée par type de surface (forêt, agricole…).
- **Sources et colonnes :** `Incendies.csv` (`Surface parcourue (m2)`, `Surface forêt (m2)`, …, `Précision des surfaces`).
- **Divergences :** m² dans la source, ha en gestion forestière ; surfaces « Estimées » (276) ou « Mesurées » (61).
- **Règle retenue :** calculs en m², synthèses en ha ; pas d'imputation des vides (D-010).
- **Unité ou granularité :** m² / ha ; un incendie.
- **Exemple :** `2012-592`, Noisiel : 10 000 m² = 1 ha, estimés.
- **Statut :** validé
- **Origine de la définition :** BDIFF, décision du groupe
- **Ajouté par :** Groupe (auteur à préciser), 2026-11-19

## I1 — Jours avec feu recensé restant sous le seuil

- **Définition :** parmi les jours-départements où au moins un feu est recensé pendant la saison Météo des forêts, part de ceux où le niveau prévu était inférieur au seuil N. KPI principal du groupe (objectif O2, question Q3).
- **Sources et colonnes :** `kpi/resultats/q3_confusion_77.csv` (`I1_jours_feu_sous_seuil_pct`).
- **Divergences :** un jour compte une fois, même s'il y a plusieurs feux ; un feu est rattaché à son jour de première alerte.
- **Règle retenue :** FN / (VP + FN), calculé séparément pour J+1 et J+2, toujours lu avec G1 et G2.
- **Unité ou granularité :** % ; département × saison.
- **Exemple :** 77, 2024–2025, J+1 : 100 % pour N = 3 ; 80 % pour N = 2.
- **Statut :** validé
- **Origine de la définition :** jeu d'indicateurs collectif (`kpi/01_diagnostic_objectifs.md`)
- **Ajouté par :** Sarra Slama, 2026-12-07

## Tranche horaire

- **Définition :** regroupement des heures d'alerte en 4 moments de la journée.
- **Sources et colonnes :** `fait_incendies.tranche_horaire`.
- **Divergences :** —
- **Règle retenue :** nuit 0h–6h, matin 6h–12h, après-midi 12h–18h, soirée 18h–24h (D-012).
- **Unité ou granularité :** un incendie.
- **Exemple :** alerte à 14h11 → après-midi.
- **Statut :** validé
- **Origine de la définition :** décision du groupe
- **Ajouté par :** Sarra Slama, 2026-12-07
