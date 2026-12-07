"""Couche « données nettoyées » : types, formats, clés et valeurs manquantes traitées.

Règles appliquées (voir docs/journal-des-decisions.md) :
- codes INSEE en texte sur 5 caractères, départements sur 2 (D-002, D-005) ;
- dates converties en heure de Paris (D-004) ;
- un vide reste un vide : aucune imputation par zéro (D-010) ;
- clé d'un incendie = Année + Numéro (D-008).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C
from . import extract as E


def _num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.astype("string").str.replace(",", ".", regex=False), errors="coerce")


def tranche_horaire(heure: pd.Series) -> pd.Series:
    out = pd.Series(pd.NA, index=heure.index, dtype="string")
    for debut, fin, lib in C.TRANCHES_HORAIRES:
        out[(heure >= debut) & (heure < fin)] = lib
    return out


def saison(mois: pd.Series) -> pd.Series:
    return mois.map({12: "Hiver", 1: "Hiver", 2: "Hiver", 3: "Printemps", 4: "Printemps",
                     5: "Printemps", 6: "Été", 7: "Été", 8: "Été", 9: "Automne",
                     10: "Automne", 11: "Automne"})


# --------------------------------------------------------------------------- BDIFF
def clean_incendies(df: pd.DataFrame | None = None) -> pd.DataFrame:
    if df is None:
        df, _ = E.lire_incendies()
    surf = {
        "Surface parcourue (m2)": "surface_parcourue_m2",
        "Surface forêt (m2)": "surface_foret_m2",
        "Surface maquis garrigues (m2)": "surface_maquis_m2",
        "Autres surfaces naturelles hors forêt (m2)": "surface_autres_naturelles_m2",
        "Surfaces agricoles (m2)": "surface_agricole_m2",
        "Autres surfaces (m2)": "surface_autres_m2",
        "Surface autres terres boisées (m2)": "surface_autres_terres_boisees_m2",
        "Surfaces non boisées naturelles (m2)": "surface_non_boisee_naturelle_m2",
        "Surfaces non boisées artificialisées (m2)": "surface_non_boisee_artificialisee_m2",
        "Surfaces non boisées (m2)": "surface_non_boisee_m2",
    }
    out = pd.DataFrame({
        "annee": pd.to_numeric(df["Année"]).astype("Int64"),
        "numero": df["Numéro"].astype("string"),
        "code_dep": df["Département"].astype("string").str.zfill(2),
        "code_insee": df["Code INSEE"].astype("string").str.zfill(5),
        "nom_commune": df["Nom de la commune"].astype("string"),
        "date_alerte_brute": df["Date de première alerte"].astype("string"),
    })
    out.insert(0, "id_incendie", out["annee"].astype("string") + "-" + out["numero"])
    dt = pd.to_datetime(out["date_alerte_brute"], format="%Y-%m-%d %H:%M:%S", errors="coerce")
    # La source est en heure locale sans fuseau : on la déclare Europe/Paris (D-004)
    out["date_alerte_locale"] = dt.dt.tz_localize(C.TZ, ambiguous=True, nonexistent="shift_forward")
    out["date"] = dt.dt.normalize()
    out["heure"] = dt.dt.hour.astype("Int64")
    out["mois"] = dt.dt.month.astype("Int64")
    out["jour_semaine"] = dt.dt.dayofweek.astype("Int64")  # 0 = lundi
    out["tranche_horaire"] = tranche_horaire(out["heure"])
    out["saison"] = saison(out["mois"])
    for src, dst in surf.items():
        out[dst] = _num(df[src])
    out["surface_parcourue_ha"] = out["surface_parcourue_m2"] / 10_000
    out["surface_foret_ha"] = out["surface_foret_m2"] / 10_000
    out["precision_surfaces"] = df["Précision des surfaces"].astype("string")
    out["nature"] = df["Nature"].astype("string")
    out["deces_ou_batiments_touches"] = df["Décès ou bâtiments touchés"].astype("string")
    out["nb_deces"] = _num(df["Nombre de décès"])
    out["nb_batiments_detruits"] = _num(df["Nombre de bâtiments totalement détruits"])
    out["nb_batiments_partiellement_detruits"] = _num(df["Nombre de bâtiments partiellement détruits"])
    out["precision_donnee"] = df["Précision de la donnée"].astype("string")
    out["donnee_partielle"] = out["precision_donnee"].eq("Données partielles ou non valides").fillna(False)
    out["est_idf"] = out["code_dep"].isin(C.DEPARTEMENTS_IDF)
    # "Type de peuplement" est vide sur 100 % des lignes : écarté (RQ4, D-010)
    return out


# --------------------------------------------------------------- Météo des forêts
def clean_mdf() -> pd.DataFrame:
    morceaux = []
    for annee in C.F_MDF:
        df = E.lire_mdf(annee).rename(columns={"dep_nom": "nom_dep"})
        df["annee_fichier"] = annee
        df["separateur_source"] = df.attrs["separateur"]
        morceaux.append(df)
    df = pd.concat(morceaux, ignore_index=True)
    utc = pd.to_datetime(df["date"], utc=True, format="ISO8601")
    loc = utc.dt.tz_convert(C.TZ)
    out = pd.DataFrame({
        "annee": df["annee_fichier"].astype("Int64"),
        "code_dep": df["num_dep"].astype("string").str.zfill(2),
        "nom_dep": df["nom_dep"].astype("string"),
        "date_publication_utc": utc,
        "date_publication_locale": loc,
        "jour_publication": loc.dt.tz_localize(None).dt.normalize(),
        "niveau_j1": pd.to_numeric(df["niveau_j1"]).astype("Int64"),
        "niveau_j2": pd.to_numeric(df["niveau_j2"]).astype("Int64"),
        "separateur_source": df["separateur_source"].astype("string"),
    })
    out["date_validite_j1"] = out["jour_publication"] + pd.Timedelta(days=C.DECALAGE_J1_JOURS)
    out["date_validite_j2"] = out["jour_publication"] + pd.Timedelta(days=C.DECALAGE_J2_JOURS)
    out["est_idf"] = out["code_dep"].isin(C.DEPARTEMENTS_IDF)
    return out


# --------------------------------------------------------------- Artificialisation
def clean_artif_commune() -> pd.DataFrame:
    df = E.lire_artif_commune()
    out = pd.DataFrame({
        "code_insee": df["commune_code"].astype("string").str.zfill(5),
        "nom_commune": df["nom"].astype("string"),
        "code_dep": df["departement_code"].astype("string").str.zfill(2),
        "code_region": df["region_code"].astype("string"),
        "epci_code": df["epci_code"].astype("string"),
        "scot_code": df["scot_code"].astype("string"),
        "millesime_1": pd.to_numeric(df["millesimes_1"]).astype("Int64"),
        "pourcent_artif_1": _num(df["pourcent_artif_1"]),
        "surface_artif_1_m2": _num(df["surface_artif_1"]),
        "millesime_2": pd.to_numeric(df["millesimes_2"]).astype("Int64"),
        "pourcent_artif_2": _num(df["pourcent_artif_2"]),
        "surface_artif_2_m2": _num(df["surface_artif_2"]),
        "flux_surface_m2": _num(df["flux_surface_1_2"]),
        "flux_pourcent": _num(df["flux_percent_1_2"]),
        "surface_commune_m2": _num(df["commune_surface"]),
    })
    out["surface_commune_ha"] = out["surface_commune_m2"] / 10_000
    return out[out["code_dep"].isin(C.DEPARTEMENTS_IDF)].reset_index(drop=True)


def clean_artif_departement() -> pd.DataFrame:
    df = E.lire_artif_departement()
    out = pd.DataFrame({
        "code_dep": df["departement_code"].astype("string").str.zfill(2),
        "nom_dep": df["nom"].astype("string"),
        "code_region": df["region_code"].astype("string"),
        "millesime_1": pd.to_numeric(df["millesimes_1"]).astype("Int64"),
        "pourcent_artif_1": _num(df["pourcent_artif_1"]),
        "surface_artif_1_m2": _num(df["surface_artif_1"]),
        "millesime_2": pd.to_numeric(df["millesimes_2"]).astype("Int64"),
        "pourcent_artif_2": _num(df["pourcent_artif_2"]),
        "surface_artif_2_m2": _num(df["surface_artif_2"]),
        "flux_surface_m2": _num(df["flux_surface_1_2"]),
        "flux_pourcent": _num(df["flux_percent_1_2"]),
    })
    return out[out["code_dep"].isin(C.DEPARTEMENTS_IDF)].reset_index(drop=True)


# ----------------------------------------------------------------------------- MOS
def clean_mos(df: pd.DataFrame | None = None) -> pd.DataFrame | None:
    """Polygones MOS (sans géométrie) : un polygone = une ligne, surfaces en m² et ha."""
    if df is None:
        df = E.lire_mos()
    if df is None:
        return None
    pt = df["Geo Point"].astype("string").str.split(",", n=1, expand=True)
    out = pd.DataFrame({
        "code_insee": df["insee"].astype("string").str.zfill(5),
        "mos2021": pd.to_numeric(df["mos2021"]).astype("Int64"),
        "poste_2021": df["Poste 2021"].astype("string"),
        "mos2025": pd.to_numeric(df["mos2025"]).astype("Int64"),
        "poste_2025": df["Poste 2025"].astype("string"),
        "surface_m2": _num(df["st_area_sh"]),
        "perimetre_m": _num(df["st_length_"]),
        "lat": _num(pt[0]),
        "lon": _num(pt[1]) if pt.shape[1] > 1 else np.nan,
        "geo_shape_present": df.get("geo_shape_present", pd.Series(True, index=df.index)),
    })
    out["code_dep"] = out["code_insee"].str[:2]
    out["surface_ha"] = out["surface_m2"] / 10_000
    return out


def agreger_mos_commune(mos: pd.DataFrame) -> pd.DataFrame:
    """Surface boisée 2025 par commune, et part déjà boisée en 2021 (D-009)."""
    m = mos.copy()
    m["deja_bois_2021"] = m["mos2021"].eq(1)
    m["w_lat"] = m["lat"] * m["surface_m2"]
    m["w_lon"] = m["lon"] * m["surface_m2"]
    g = m.groupby("code_insee").agg(
        nb_polygones_foret_2025=("surface_m2", "size"),
        surface_foret_2025_ha=("surface_ha", "sum"),
        w_lat=("w_lat", "sum"), w_lon=("w_lon", "sum"), s=("surface_m2", "sum"),
    )
    deja = m[m["deja_bois_2021"]].groupby("code_insee")["surface_ha"].sum()
    g["surface_foret_deja_2021_ha"] = deja.reindex(g.index).fillna(0.0)
    g["surface_devenue_foret_2021_2025_ha"] = g["surface_foret_2025_ha"] - g["surface_foret_deja_2021_ha"]
    g["lat_centre_foret"] = g["w_lat"] / g["s"]
    g["lon_centre_foret"] = g["w_lon"] / g["s"]
    return g.drop(columns=["w_lat", "w_lon", "s"]).reset_index()
