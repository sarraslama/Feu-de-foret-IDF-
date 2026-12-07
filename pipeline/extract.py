"""Couche « données brutes » : lecture des fichiers reçus, sans aucune modification.

Chaque fonction lit le fichier tel qu'il est (toutes les colonnes en texte) afin que
les transformations soient explicites dans clean.py. Aucun fichier de data/raw/ n'est
jamais réécrit.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import pandas as pd

from . import config as C


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def manifeste() -> pd.DataFrame:
    """Inventaire des fichiers bruts présents : taille, lignes, empreinte (historisation)."""
    lignes = []
    fichiers = [C.F_INCENDIES, *C.F_MDF.values(), C.F_ARTIF_COMMUNE, C.F_ARTIF_DEPARTEMENT, C.F_MOS]
    for p in fichiers:
        if not p.exists():
            lignes.append({"fichier": p.name, "present": False})
            continue
        with open(p, "rb") as f:
            n = sum(1 for _ in f)
        lignes.append({"fichier": p.name, "present": True, "octets": p.stat().st_size,
                       "lignes_physiques": n, "sha256": sha256(p)})
    return pd.DataFrame(lignes)


def lire_incendies() -> tuple[pd.DataFrame, list[str]]:
    """BDIFF : 3 lignes de métadonnées avant l'en-tête, séparateur ';'."""
    with open(C.F_INCENDIES, encoding="utf-8") as f:
        meta = [next(f).strip() for _ in range(3)]
    df = pd.read_csv(C.F_INCENDIES, sep=";", skiprows=3, dtype=str, keep_default_na=False,
                     na_values=[""])
    return df, meta


def lire_mdf(annee: int) -> pd.DataFrame:
    """Météo des forêts : séparateur ',' en 2024-2025, ';' en 2026 (détecté automatiquement)."""
    path = C.F_MDF[annee]
    with open(path, encoding="utf-8") as f:
        entete = f.readline()
    sep = ";" if entete.count(";") > entete.count(",") else ","
    df = pd.read_csv(path, sep=sep, dtype=str)
    df.attrs["separateur"] = sep
    df.attrs["annee_fichier"] = annee
    return df


def lire_artif_commune() -> pd.DataFrame:
    return pd.read_csv(C.F_ARTIF_COMMUNE, dtype=str)


def lire_artif_departement() -> pd.DataFrame:
    return pd.read_csv(C.F_ARTIF_DEPARTEMENT, dtype=str)


def lire_mos(avec_geometrie: bool = False) -> pd.DataFrame | None:
    """MOS : BOM UTF-8, séparateur ';'. La géométrie (lourde) n'est lue que si demandée."""
    if not C.F_MOS.exists():
        return None
    cols = ["Geo Point", "mos2021", "Poste 2021", "mos2025", "Poste 2025", "insee",
            "st_area_sh", "st_length_", "Geo Shape"]
    if not avec_geometrie:
        cols = [c for c in cols if c != "Geo Shape"]
        # on garde un indicateur de présence de la géométrie sans charger son contenu
        df = pd.read_csv(C.F_MOS, sep=";", dtype=str, encoding="utf-8-sig", usecols=cols)
        geo = pd.read_csv(C.F_MOS, sep=";", encoding="utf-8-sig", usecols=["Geo Shape"],
                          converters={"Geo Shape": lambda v: bool(v)})
        df["geo_shape_present"] = geo["Geo Shape"].astype(bool).values
        return df
    return pd.read_csv(C.F_MOS, sep=";", dtype=str, encoding="utf-8-sig", usecols=cols)
