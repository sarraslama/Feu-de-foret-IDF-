"""Tests du pipeline : `python -m pytest -q` depuis la racine du dépôt.

Ils vérifient les règles de qualité bloquantes et les propriétés du modèle (grain, clés,
cardinalités) — la « preuve » des jalons du planning (spécification, section 12).
"""
import pandas as pd
import pytest

from pipeline import clean, config as C, mart, quality


@pytest.fixture(scope="module")
def donnees():
    inc = clean.clean_incendies()
    mdf = clean.clean_mdf()
    artif_c = clean.clean_artif_commune()
    artif_d = clean.clean_artif_departement()
    mos = clean.clean_mos()
    return inc, mdf, artif_c, artif_d, mos


def test_aucune_regle_bloquante(donnees):
    rapport = quality.controler(*donnees)
    assert (rapport["statut"] != "BLOQUANT").all(), rapport[rapport["statut"] == "BLOQUANT"]


def test_cle_incendie_unique(donnees):
    inc = donnees[0]
    assert inc["id_incendie"].is_unique
    assert len(inc) == 347


def test_codes_geographiques_formates(donnees):
    inc, mdf, artif_c, *_ = donnees
    assert inc["code_insee"].str.fullmatch(r"\d{5}|2[AB]\d{3}").all()
    assert mdf["code_dep"].str.len().eq(2).all() or mdf["code_dep"].str.len().le(3).all()
    assert set(C.DEPARTEMENTS_IDF) <= set(mdf["code_dep"])
    assert artif_c["code_insee"].str.len().eq(5).all()


def test_mdf_harmonise(donnees):
    mdf = donnees[1]
    assert "nom_dep" in mdf and mdf["nom_dep"].notna().all()   # dep_nom (2025) renommé
    assert mdf.loc[mdf.code_dep == "77", "nom_dep"].eq("Seine-et-Marne").all()
    # J+1 = lendemain de la publication
    assert ((mdf["date_validite_j1"] - mdf["jour_publication"]).dt.days == 1).all()


def test_pas_d_imputation_par_zero(donnees):
    inc = donnees[0]
    brut = pd.read_csv(C.F_INCENDIES, sep=";", skiprows=3, dtype=str)
    assert inc["surface_foret_m2"].isna().sum() == brut["Surface forêt (m2)"].isna().sum()


def test_grain_fait_jour_departement(donnees):
    inc, mdf, *_ = donnees
    fj = mart.fait_jour_departement(mdf, inc[inc["est_idf"]])
    assert not fj.duplicated(["code_dep", "date"]).any()
    # tous les feux IDF tombant dans une fenêtre MDF sont bien comptés une fois
    assert fj.loc[fj.evaluable, "nb_incendies"].sum() == 39


def test_fait_incendies_conserve_les_lignes(donnees):
    inc, mdf, *_ = donnees
    fi = mart.fait_incendies(inc[inc["est_idf"]], mdf[mdf["est_idf"]])
    assert len(fi) == inc["est_idf"].sum()
