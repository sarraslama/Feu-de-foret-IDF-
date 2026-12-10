"""Point d'entrée unique : `python run_pipeline.py`

Étapes : manifeste des bruts -> nettoyage -> contrôles qualité -> mart -> indicateurs.
Aucun appel réseau : tout est recalculé depuis data/raw/ (contrainte « retraiter sans
rappeler les API »).
"""
from __future__ import annotations
import sys
import pandas as pd
from pipeline import clean, config as C, extract, kpi, mart, quality, roi

def _ecrire(df: pd.DataFrame, dossier, nom: str) -> None:
    dossier.mkdir(parents=True, exist_ok=True)
    # Arrondi à 6 décimales : sorties identiques quel que soit l'ordinateur / la version de pandas
    df = df.copy()
    flottants = df.select_dtypes("float").columns
    df[flottants] = df[flottants].round(6)
    df.to_csv(dossier / f"{nom}.csv", index=False, encoding="utf-8")
    print(f"  - {dossier.relative_to(C.ROOT)}/{nom}.csv ({len(df)} lignes)")

def _md_table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lignes = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lignes.append("| " + " | ".join(str(r[c]).replace("|", "/") for c in cols) + " |")
    return "\n".join(lignes)


def main() -> int:
    print("1/5 Manifeste des données brutes")
    man = extract.manifeste()
    _ecrire(man, C.CLEAN, "manifeste_raw")

    print("2/5 Nettoyage")
    inc = clean.clean_incendies()
    mdf = clean.clean_mdf()
    artif_c = clean.clean_artif_commune()
    artif_d = clean.clean_artif_departement()
    mos = clean.clean_mos()
    mos_c = clean.agreger_mos_commune(mos) if mos is not None else None
    for df, nom in [(inc, "incendies"), (mdf, "meteo_des_forets"), (artif_c, "artif_commune_idf"),
                    (artif_d, "artif_departement_idf")] + ([(mos_c, "mos_foret_par_commune")] if mos_c is not None else []):
        _ecrire(df, C.CLEAN, nom)

    print("3/5 Contrôles qualité")
    rapport = quality.controler(inc, mdf, artif_c, artif_d, mos)
    C.DOCS_QUALITE.mkdir(parents=True, exist_ok=True)
    (C.DOCS_QUALITE / "rapport-qualite.md").write_text(
        "# Rapport qualité — généré par `run_pipeline.py`\n\n"
        "Rapport déterministe : il ne change que si les données ou les règles changent.\n\n"
        "Statuts : OK / ALERTE (on continue en le signalant) / TOLÉRÉ / BLOQUANT (arrêt).\n\n"
        + _md_table(rapport) + "\n\n## Manifeste des fichiers bruts\n\n" + _md_table(man) + "\n",
        encoding="utf-8")
    print(rapport[["regle", "statut", "observe"]].to_string(index=False))
    quality.verifier_bloquants(rapport)

    print("4/5 Modèle analytique (data/mart)")
    fi = mart.fait_incendies(inc[inc["est_idf"]], mdf[mdf["est_idf"]])
    fj = mart.fait_jour_departement(mdf, inc[inc["est_idf"]])
    dc = mart.dim_commune(artif_c, inc[inc["est_idf"]], mos_c)
    dd = mart.dim_departement(artif_d, inc[inc["est_idf"]], mos_c)
    for df, nom in [(dd, "dim_departement"), (dc, "dim_commune"), (mart.dim_temps(), "dim_temps"),
                    (mart.dim_niveau_mdf(), "dim_niveau_mdf"), (fi, "fait_incendies"),
                    (fj, "fait_jour_departement")]:
        _ecrire(df, C.MART, nom)

    print("5/5 Indicateurs (kpi/resultats)")
    q1 = kpi.q1_communes(fi, dc)
    _ecrire(q1, C.KPI_RESULTATS, "q1_communes_77")
    _ecrire(kpi.q1_profil_touchees(dc), C.KPI_RESULTATS, "q1_profil_communes_touchees_77")
    for nom, t in kpi.q2_repartition(fi).items():
        _ecrire(t, C.KPI_RESULTATS, f"q2_{nom}_77")
    for nom, t in kpi.q2_repartition(fi, dep=None).items():
        _ecrire(t, C.KPI_RESULTATS, f"q2_{nom}_idf")
    _ecrire(kpi.q2_hors_saison_mdf(fi), C.KPI_RESULTATS, "q2_hors_saison_mdf_77")
    _ecrire(kpi.q3_confusion(fj, fi), C.KPI_RESULTATS, "q3_confusion_77")
    _ecrire(kpi.q3_confusion(fj, fi, deps=tuple(C.DEPARTEMENTS_IDF)), C.KPI_RESULTATS, "q3_confusion_idf")
    _ecrire(kpi.q3_feux_par_niveau(fi), C.KPI_RESULTATS, "q3_feux_par_niveau_77")
    _ecrire(kpi.q4_scenarios(fi, q1), C.KPI_RESULTATS, "q4_scenarios_ciblage_77")
    expo = roi.exposition(fi)
    _ecrire(expo, C.KPI_RESULTATS, "roi_exposition_creneau_77")
    _ecrire(roi.scenarios(expo), C.KPI_RESULTATS, "roi_scenarios")
    _ecrire(roi.plafond(expo), C.KPI_RESULTATS, "roi_plafond")
    _ecrire(roi.echeancier(roi.parametres("Central"), expo), C.KPI_RESULTATS, "roi_echeancier_central")
    _ecrire(roi.sensibilite(expo), C.KPI_RESULTATS, "roi_sensibilite")
    print("Terminé.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
