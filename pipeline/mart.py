"""Couches « consolidée » et « prête pour l'analyse » : modèle en étoile lu par le tableau de bord.

Dimensions : dim_departement, dim_commune, dim_temps, dim_niveau_mdf
Faits      : fait_incendies (grain : 1 incendie)
             fait_jour_departement (grain : 1 département × 1 jour de validité MDF)
"""
from __future__ import annotations

import pandas as pd

from . import config as C
from .clean import saison

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MOIS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août",
        "Septembre", "Octobre", "Novembre", "Décembre"]


def dim_departement(artif_d, inc, mos_c) -> pd.DataFrame:
    d = artif_d.rename(columns={"pourcent_artif_1": "pourcent_artif_millesime_1",
                                "pourcent_artif_2": "pourcent_artif_2021"}).copy()
    d["est_focus_sdis77"] = d["code_dep"].eq(C.DEPARTEMENT_FOCUS)
    if mos_c is not None:
        f = mos_c.assign(code_dep=mos_c["code_insee"].str[:2]).groupby("code_dep")["surface_foret_2025_ha"].sum()
        d["surface_foret_2025_ha"] = d["code_dep"].map(f)
    n = inc.groupby("code_dep").size()
    d["nb_incendies_2006_2025"] = d["code_dep"].map(n).fillna(0).astype(int)
    return d[["code_dep", "nom_dep", "est_focus_sdis77", "millesime_1", "pourcent_artif_millesime_1",
              "millesime_2", "pourcent_artif_2021", "flux_surface_m2", "flux_pourcent",
              *(["surface_foret_2025_ha"] if mos_c is not None else []), "nb_incendies_2006_2025"]]


def dim_commune(artif_c, inc, mos_c) -> pd.DataFrame:
    d = artif_c[["code_insee", "nom_commune", "code_dep", "epci_code", "surface_commune_ha",
                 "millesime_1", "pourcent_artif_1", "pourcent_artif_2", "flux_surface_m2",
                 "flux_pourcent"]].rename(columns={"pourcent_artif_2": "pourcent_artif_2021",
                                                   "pourcent_artif_1": "pourcent_artif_millesime_1"})
    if mos_c is not None:
        d = d.merge(mos_c, on="code_insee", how="left")
        for c in ["nb_polygones_foret_2025", "surface_foret_2025_ha", "surface_foret_deja_2021_ha",
                  "surface_devenue_foret_2021_2025_ha"]:
            d[c] = d[c].fillna(0)
        d["part_foret_2025_pct"] = 100 * d["surface_foret_2025_ha"] / d["surface_commune_ha"]
    g = inc.groupby("code_insee").agg(nb_incendies_2006_2025=("id_incendie", "size"),
                                      surface_brulee_ha=("surface_parcourue_ha", "sum"))
    d = d.merge(g, on="code_insee", how="left")
    d["nb_incendies_2006_2025"] = d["nb_incendies_2006_2025"].fillna(0).astype(int)
    d["surface_brulee_ha"] = d["surface_brulee_ha"].fillna(0.0)
    d["a_connu_un_incendie"] = d["nb_incendies_2006_2025"] > 0
    # Rattachement clair pour les communes touchées absentes du référentiel (RQ7)
    manq = inc[~inc["code_insee"].isin(d["code_insee"]) & inc["est_idf"]]
    if len(manq):
        ajout = manq.groupby(["code_insee", "nom_commune", "code_dep"]).size().rename(
            "nb_incendies_2006_2025").reset_index()
        d = pd.concat([d, ajout], ignore_index=True)
    return d


def dim_temps(debut="2006-01-01", fin="2026-12-31") -> pd.DataFrame:
    j = pd.DataFrame({"date": pd.date_range(debut, fin, freq="D")})
    j["annee"] = j["date"].dt.year
    j["mois"] = j["date"].dt.month
    j["nom_mois"] = j["mois"].map(lambda m: MOIS[m - 1])
    j["jour_semaine_num"] = j["date"].dt.dayofweek + 1
    j["jour_semaine"] = j["date"].dt.dayofweek.map(lambda k: JOURS[k])
    j["semaine_iso"] = j["date"].dt.isocalendar().week.astype(int)
    j["saison"] = saison(j["mois"])
    j["est_weekend"] = j["jour_semaine_num"] >= 6
    j["periode_mdf_juin_sept"] = j["mois"].between(6, 9)
    return j


def dim_niveau_mdf() -> pd.DataFrame:
    return pd.DataFrame({"niveau": list(C.NIVEAUX_MDF), "libelle": list(C.NIVEAUX_MDF.values())})


def fait_incendies(inc: pd.DataFrame, mdf: pd.DataFrame) -> pd.DataFrame:
    f = inc.drop(columns=["date_alerte_locale"]).copy()
    f["date_heure_alerte"] = inc["date_alerte_locale"].dt.tz_localize(None)
    # Niveau MDF prévu pour le jour du feu, dans le département du feu (NA hors saison MDF)
    j1 = mdf[["code_dep", "date_validite_j1", "niveau_j1"]].rename(
        columns={"date_validite_j1": "date", "niveau_j1": "niveau_mdf_prevu_j1"})
    j2 = mdf[["code_dep", "date_validite_j2", "niveau_j2"]].rename(
        columns={"date_validite_j2": "date", "niveau_j2": "niveau_mdf_prevu_j2"})
    f = f.merge(j1, on=["code_dep", "date"], how="left").merge(j2, on=["code_dep", "date"], how="left")
    f["couvert_par_mdf"] = f["niveau_mdf_prevu_j1"].notna()
    return f


def fait_jour_departement(mdf: pd.DataFrame, inc: pd.DataFrame) -> pd.DataFrame:
    """Grain : 1 département IDF × 1 jour de validité couvert par la MDF (Q3)."""
    m = mdf[mdf["est_idf"]]
    j1 = m[["annee", "code_dep", "date_validite_j1", "niveau_j1"]].rename(
        columns={"date_validite_j1": "date", "niveau_j1": "niveau_prevu_j1"})
    j2 = m[["code_dep", "date_validite_j2", "niveau_j2"]].rename(
        columns={"date_validite_j2": "date", "niveau_j2": "niveau_prevu_j2"})
    f = j1.merge(j2, on=["code_dep", "date"], how="left")
    g = inc.groupby(["code_dep", "date"]).agg(nb_incendies=("id_incendie", "size"),
                                              surface_brulee_ha=("surface_parcourue_ha", "sum"))
    f = f.merge(g, on=["code_dep", "date"], how="left")
    f["nb_incendies"] = f["nb_incendies"].fillna(0).astype(int)
    f["surface_brulee_ha"] = f["surface_brulee_ha"].fillna(0.0)
    f["feu_recense"] = f["nb_incendies"] > 0
    # Les incendies ne sont connus que jusqu'au 31/12/2025 : 2026 n'est pas évaluable (D-006)
    f["evaluable"] = f["date"] <= pd.Timestamp("2025-12-31")
    return f.sort_values(["code_dep", "date"]).reset_index(drop=True)
