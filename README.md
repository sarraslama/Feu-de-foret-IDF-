# Feux de forêt — Île-de-France (focus Seine-et-Marne, SDIS 77)

Projet HETIC MD5 — UE01 *Stratégie business data-driven* (Modélisation et pipeline de données, KPI).

**Commanditaire** : direction du SDIS 77. **Décision à éclairer** : où et quand concentrer prévention et surveillance des feux de forêt, et sur quel niveau de la Météo des forêts déclencher les renforts pour la saison 2027.

## Équipe

| Rôle | Membre | Responsable de |
|---|---|---|
| Cheffe de projet | Fatiha Bouhadad | Dépôt, tickets, checkpoints, journal des décisions |
| Responsable sources | Takwa Maraghni | Inventaire, fiches d'identité, matrice questions × sources |
| Responsable qualité et conformité | Yassmine Kenane | Règles de qualité, tests, données personnelles |
| Responsable pipeline et modèle | Sarra Slama | Chargement, consolidation, entrepôt |

## Questions (référence : `docs/specification.md`, section 2)

| N° | Question |
|---|---|
| Q1 | Quelles communes de Seine-et-Marne sont les plus touchées, et qu'est-ce qui les caractérise ? |
| Q2 | À quelles périodes et à quelles heures les feux sont-ils le plus souvent signalés ? |
| Q3 | Quelle est l'ampleur des faux positifs et faux négatifs de la Météo des forêts selon le seuil (2, 3 ou 4) ? |
| Q4 | Quel ciblage (communes × mois × créneau) couvre le plus de feux pour le moins d'effort ? |

## Premiers résultats (Seine-et-Marne, feux recensés BDIFF 2012–2025)

- **Q1** — 293 feux (84 % de l'IDF). Fontainebleau : 51 % des feux et 59 % de la surface brûlée ; 10 communes = 73 % des feux. Les communes touchées sont deux fois plus boisées (médiane 24,9 % contre 13,2 %).
- **Q2** — 59 % des alertes entre 12h et 18h ; 79 % des feux d'avril à août ; **36 % des feux hors de la saison Météo des forêts** (juin–septembre), surtout au printemps.
- **Q3** — Saisons 2024–2025 : aucun des 30 jours avec feu recensé n'avait été annoncé en « danger élevé » (niveau ≥ 3) : **I1 = 100 %**. Au seuil 2, I1 = 80 % et 72,7 % des jours d'alerte sont sans feu (G1). Volume faible : à confirmer avec la saison 2026.
- **Q4** — Surveiller toutes les communes de mars à septembre entre 10h et 20h couvre 76 % des feux passés pour 24 % du temps de l'année.

Indicateurs : `kpi/01_diagnostic_objectifs.md` (objectifs et KPI du groupe) et `kpi/02_valeurs_de_reference.md` (valeurs calculées) · limites : `docs/specification.md`, section 14.

## Recommandation 2027 et ROI prévisionnel

Objectif de rang 1 : **O1, couverture des feux dans l'espace et le temps** (classement : `kpi/04_classement_objectifs.md`).

1. **Dix communes prioritaires** (73 % des feux du 77), en commençant par **Fontainebleau** (51 %) ; les neuf autres servent de témoins en 2027.
2. **Avril à août, 12 h-18 h, mercredis et dimanches** : 43 jours, 258 heures-équipe.
3. **Météo des forêts en appui, pas en déclencheur** : au seuil orange, aucun jour avec feu de 2024-2025 n'était annoncé.
4. **Évaluation** à l'automne 2027, décision fin 2029, par rapport à la référence 2012-2025 et aux communes témoins (`kpi/03_attribution.md`).

Coût sur 3 saisons : **63 k€** au scénario central (32 à 90 k€). Le créneau visé brûle 1,1 ha par saison : le ROI monétaire est négatif dans les trois scénarios (−73 % à −100 %) et ne devient positif que si le pilote empêche un feu majeur. Détail : `kpi/05_dossier_roi.md` ; simulation : page 5 du tableau de bord.

## Lancer le pipeline

```bash
git clone https://github.com/sarraslama/Feu-de-foret-IDF-.git
cd Feu-de-foret-IDF-
python -m venv .venv
source .venv/bin/activate            # Windows : .venv\Scripts\activate
pip install -r requirements.txt
# Déposer le fichier MOS dans data/raw/ (voir data/raw/README.md)
python scripts/profil_sources.py     # -> docs/qualite/profil-sources.md
python run_pipeline.py               # -> data/clean, data/mart, kpi/resultats, docs/qualite/rapport-qualite.md
python -m pytest -q                  # 7 tests
pip install -r restitution/requirements.txt
python -m streamlit run restitution/app.py   # tableau de bord sur http://localhost:8501
```

Le pipeline s'arrête si une règle de qualité **bloquante** échoue (RQ1, RQ2, RQ3, RQ8).

## Organisation du dépôt

```
├── run_pipeline.py              point d'entrée unique
├── pipeline/                    config, extract, clean, quality, mart, kpi
├── scripts/profil_sources.py    profil des sources
├── tests/                       tests pytest
├── restitution/                 tableau de bord Streamlit (app.py)
├── data/
│   ├── raw/                     fichiers reçus, jamais modifiés (+ README, empreintes)
│   ├── clean/                   données nettoyées (régénérées, non versionnées)
│   └── mart/                    modèle en étoile lu par le tableau de bord
├── notebooks/                   explorations (qualité, visualisation)
├── kpi/
│   ├── 01_diagnostic_objectifs.md   diagnostic, objectifs O1-O3, KPI du groupe (I1 principal)
│   ├── 02_valeurs_de_reference.md   valeurs mesurées de I1, G1, G2, I4, I5
│   ├── 03_attribution.md            référence, bruit, communes témoins du pilote
│   ├── 04_classement_objectifs.md   classement O1-O3, reports, recommandations 2027
│   ├── 05_dossier_roi.md            coûts, bénéfices, ROI, échéancier, sensibilité
│   ├── individuels/                 contributions KPI1 à KPI4
│   └── resultats/                   indicateurs calculés (CSV)
└── docs/
    ├── specification.md         plan du projet (questions Q1–Q4 = référence)
    ├── architecture.md          schéma Mermaid, modèle en étoile, stack
    ├── journal-des-decisions.md décisions D-001 à D-023
    ├── glossaire.md
    ├── analyse/                 analyse collective et analyses individuelles de la commande
    ├── sources/                 fiches de référence, inventaire, matrice (+ individuelles/)
    ├── qualite/                 profil des sources, rapports qualité
    └── livrables/               documents rendus
```

## Règles de travail

- Un ticket par tâche, une branche par ticket (`feat/…`, `docs/…`, `fix/…`), une pull request relue par le ou la responsable du domaine.
- Commits atomiques au format `type(portée): message` (`feat`, `fix`, `docs`, `data`, `chore`, `test`).
- Toute décision qui change un chiffre, une source ou une définition est consignée dans `docs/journal-des-decisions.md`.
- On ne modifie jamais `data/raw/`.
