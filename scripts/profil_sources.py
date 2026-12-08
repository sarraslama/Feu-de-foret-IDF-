"""Profil des sources (spécification, section 9) : `python scripts/profil_sources.py`

Produit docs/qualite/profil-sources.md : pour chaque source filtrée sur l'Île-de-France,
volumétrie, taux de remplissage de chaque colonne, bornes de dates et entités présentes
comparées au référentiel des 8 départements. Chaque chiffre de la spécification vient d'ici.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402

from pipeline import config as C, extract as E  # noqa: E402


def remplissage(df: pd.DataFrame) -> str:
    lignes = ["| Colonne | Remplies | Vides | Taux de remplissage |", "|---|---|---|---|"]
    for c in df.columns:
        n = int(df[c].notna().sum())
        lignes.append(f"| `{c}` | {n} | {len(df) - n} | {n / len(df):.1%} |")
    return "\n".join(lignes)


def main() -> None:
    out = ["# Profil des sources — Île-de-France", "",
           "Généré par `scripts/profil_sources.py` à partir des fichiers de `data/raw/`.", ""]

    inc, meta = E.lire_incendies()
    inc["Département"] = inc["Département"].str.zfill(2)
    dates = pd.to_datetime(inc["Date de première alerte"])
    out += ["## BDIFF — `Incendies.csv`", "", "Métadonnées d'export :", ""]
    out += [f"- `{m}`" for m in meta]
    out += ["", f"- Lignes : **{len(inc)}** ; `Numéro` distincts : {inc['Numéro'].nunique()} ; "
            f"couples (Année, Numéro) distincts : {len(inc.drop_duplicates(['Année', 'Numéro']))}",
            f"- Dates de première alerte : du {dates.min()} au {dates.max()}",
            f"- Départements présents : {inc['Département'].value_counts().to_dict()} "
            f"(absents du référentiel IDF : {sorted(set(C.DEPARTEMENTS_IDF) - set(inc['Département']))})",
            f"- Communes distinctes : {inc['Code INSEE'].nunique()}", "", remplissage(inc), ""]

    out += ["## Météo des forêts — `mdf_2024.csv`, `mdf_2025.csv`, `mdf_2026.csv`", ""]
    for annee in C.F_MDF:
        m = E.lire_mdf(annee)
        sep = m.attrs["separateur"]
        cols = list(m.columns)
        m["num_dep"] = m["num_dep"].str.zfill(2)
        idf = m[m["num_dep"].isin(C.DEPARTEMENTS_IDF)]
        out += [f"### {annee}", "",
                f"- Séparateur `{sep}` ; colonnes : {', '.join(f'`{c}`' for c in cols)}",
                f"- National : {len(m)} lignes, {m['num_dep'].nunique()} départements, "
                f"{m['date'].nunique()} dates de publication",
                f"- IDF : {len(idf)} lignes ; du `{idf['date'].min()}` au `{idf['date'].max()}` ; "
                f"doublons département × date : {int(idf.duplicated(['num_dep', 'date']).sum())}",
                f"- IDF `niveau_j1` : {idf['niveau_j1'].value_counts().sort_index().to_dict()} ; "
                f"`niveau_j2` : {idf['niveau_j2'].value_counts().sort_index().to_dict()}",
                f"- Seine-et-Marne `niveau_j1` : "
                f"{idf.loc[idf.num_dep == '77', 'niveau_j1'].value_counts().sort_index().to_dict()}",
                f"- Valeurs vides (IDF) : {int(idf.isna().sum().sum())}", ""]

    a = E.lire_artif_commune()
    a = a[a["departement_code"].isin(C.DEPARTEMENTS_IDF)]
    out += ["## Artificialisation — `artif-commune.csv` (filtre IDF)", "",
            f"- Communes : **{len(a)}** ; par département : "
            f"{a['departement_code'].value_counts().sort_index().to_dict()}",
            f"- Millésimes : {a.groupby('departement_code')['millesimes_1'].first().to_dict()} → "
            f"{a['millesimes_2'].unique().tolist()}",
            f"- Flux de surface négatifs : {int((pd.to_numeric(a['flux_surface_1_2']) < 0).sum())}", "",
            remplissage(a), ""]
    d = E.lire_artif_departement()
    d = d[d["departement_code"].isin(C.DEPARTEMENTS_IDF)]
    out += ["## Artificialisation — `artif-departement.csv` (filtre IDF)", "",
            f"- Départements : {len(d)} ; valeurs vides : {int(d.isna().sum().sum())}", ""]

    mos = E.lire_mos()
    if mos is not None:
        mos["dep"] = mos["insee"].str[:2]
        out += ["## MOS — `mos-occupation-du-sol-2025-and-2021-…csv`", "",
                f"- Polygones : **{len(mos)}** ; codes INSEE distincts : {mos['insee'].nunique()}",
                f"- `Geo Shape` vides : {int((~mos['geo_shape_present']).sum())}",
                f"- `mos2025` : {mos['mos2025'].value_counts().to_dict()} → l'extrait ne contient que "
                "les polygones « Bois ou forêts » en 2025",
                f"- `mos2021` (classe de ces mêmes polygones en 2021) : "
                f"{mos['Poste 2021'].value_counts().to_dict()}",
                f"- Polygones par département : {mos['dep'].value_counts().sort_index().to_dict()}", ""]
    else:
        out += ["## MOS", "", "Fichier absent de `data/raw/` (voir `data/raw/README.md`).", ""]

    cible = C.DOCS_QUALITE / "profil-sources.md"
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text("\n".join(out), encoding="utf-8")
    print(f"Écrit : {cible.relative_to(C.ROOT)}")


if __name__ == "__main__":
    main()
