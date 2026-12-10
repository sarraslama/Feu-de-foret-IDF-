# Architecture data et stack

Responsable : Sarra Slama (pipeline et modèle). Questions Q1–Q4 : `docs/specification.md`, section 2. Décisions : `docs/journal-des-decisions.md`.

## 1. Schéma

```mermaid
flowchart LR
    subgraph S["Sources (reçues telles quelles)"]
        B["BDIFF<br/>Incendies.csv"]
        M["Météo des forêts<br/>mdf_2024 / 2025 / 2026"]
        O["MOS IDF<br/>forêts 2025"]
        A["Artificialisation<br/>commune / département"]
    end

    subgraph R["data/raw/ — brutes"]
        R1["7 CSV intacts<br/>+ empreintes SHA-256"]
    end

    subgraph C["data/clean/ — nettoyées"]
        C1["incendies"]
        C2["meteo_des_forets"]
        C3["mos_foret_par_commune"]
        C4["artif_commune_idf<br/>artif_departement_idf"]
        Q{{"Règles qualité<br/>RQ1–RQ10"}}
    end

    subgraph D["data/mart/ — prêtes pour l'analyse"]
        F1["fait_incendies<br/>1 ligne = 1 feu"]
        F2["fait_jour_departement<br/>1 ligne = 1 dép. × 1 jour MDF"]
        D1["dim_commune"]
        D2["dim_departement"]
        D3["dim_temps"]
        D4["dim_niveau_mdf"]
    end

    subgraph K["Restitution"]
        K1["kpi/resultats/*.csv"]
        K2["Streamlit<br/>tableau de bord SDIS 77"]
    end

    B & M & O & A --> R1
    R1 --> C1 & C2 & C3 & C4
    C1 & C2 & C3 & C4 --> Q
    Q -->|aucune règle bloquante| F1 & F2 & D1 & D2 & D3 & D4
    F1 & F2 & D1 & D2 & D3 & D4 --> K1 --> K2
```

## 2. Couches

| Couche | Rôle | Contenu | Outil | Questions servies | Mise à jour |
|---|---|---|---|---|---|
| Sources | Ce que l'on reçoit | BDIFF (347 feux IDF 2006–2025), MDF 2024–2026, MOS forêts 2025, artificialisation 2017/2018–2021 | Exports data.gouv.fr / BDIFF / Météo-France | Q1–Q4 | À chaque nouvel export |
| Données brutes | Conservées sans modification | `data/raw/` + `data/raw/README.md` (date, empreinte) ; MOS hors Git (D-013) | Dossier + Git | Toutes (reproductibilité) | À chaque réception |
| Données nettoyées | Types, formats, clés, valeurs manquantes | Codes INSEE / département en texte, dates en heure de Paris, MDF harmonisée, dates de validité J+1/J+2, surfaces en ha, MOS agrégé par commune | `pipeline/clean.py` | Q1–Q4 | À chaque exécution |
| Contrôles | Fiabilité avant chargement | RQ1–RQ10 → `docs/qualite/rapport-qualite.md` ; arrêt si règle bloquante | `pipeline/quality.py` | Q1–Q4 | À chaque exécution |
| Données consolidées / prêtes pour l'analyse | Sources croisées au même grain, modèle en étoile | Faits : `fait_incendies`, `fait_jour_departement` ; dimensions : `dim_commune`, `dim_departement`, `dim_temps`, `dim_niveau_mdf` | `pipeline/mart.py` | Q1 (communes), Q2 (temps), Q3 (jour × département), Q4 (les trois) | À chaque exécution |
| Restitution | Ce que lit le SDIS 77 | Indicateurs `kpi/resultats/`, tableau de bord Streamlit (6 pages) | `pipeline/kpi.py`, `restitution/app.py` (Streamlit, D-018) | Q1–Q4 | Synchronisée avec `data/mart/` |

## 3. Modèle en étoile

| Table | Grain | Clé | Relations (1 → *) |
|---|---|---|---|
| `fait_incendies` | 1 incendie | `id_incendie` (Année-Numéro) | `dim_commune[code_insee]`, `dim_temps[date]`, `dim_niveau_mdf[niveau]` → `niveau_mdf_prevu_j1` (le département passe par `dim_commune`, pour éviter deux chemins de filtre) |
| `fait_jour_departement` | 1 département × 1 jour de validité MDF | (`code_dep`, `date`) | `dim_departement[code_dep]`, `dim_temps[date]`, `dim_niveau_mdf[niveau]` → `niveau_prevu_j1` |
| `dim_commune` | 1 commune IDF (1 267) | `code_insee` | `dim_departement[code_dep]` |
| `dim_departement` | 1 département IDF (8) | `code_dep` | — |
| `dim_temps` | 1 jour, 2006–2026 | `date` | — |
| `dim_niveau_mdf` | 1 niveau (1–4) | `niveau` | — |

Le tableau de bord (`restitution/app.py`) lit ces tables et recalcule les indicateurs (I1, G1, G2…) ; mode d'emploi : `restitution/README.md`.

## 4. Stack

- **Pipeline** : Python 3.10+, pandas (D-014) — `python run_pipeline.py` reconstruit tout depuis `data/raw/`, sans appel réseau.
- **Tests** : pytest — `python -m pytest -q`.
- **Stockage** : CSV en arborescence `raw / clean / mart`.
- **Restitution** : Streamlit + Plotly (gratuits), `python -m streamlit run restitution/app.py` (D-018, remplace Power BI prévu en D-014).
- **Versionnement** : GitHub, une branche par ticket, pull requests relues selon les rôles.

## 5. Arborescence

```
pipeline/          code du pipeline (config, extract, clean, quality, mart, kpi)
run_pipeline.py    point d'entrée
scripts/           profil des sources
tests/             tests pytest
data/raw/          bruts (MOS hors Git)
data/clean/        nettoyées (régénérées, non versionnées)
data/mart/         tables du modèle (versionnées, lues par le tableau de bord)
restitution/       tableau de bord Streamlit (app.py)
kpi/               objectifs, fiches d'indicateurs, résultats
docs/              spécification, sources, journal, glossaire, qualité
```
