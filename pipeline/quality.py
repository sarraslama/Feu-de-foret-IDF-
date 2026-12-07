"""Règles de qualité RQ1 à RQ10 (spécification, section 9).

Chaque règle renvoie : sélecteur, prédicat, seuil, valeur observée, statut et décision.
Statuts : OK, ALERTE (on continue en le signalant), BLOQUANT (le pipeline s'arrête).
"""
from __future__ import annotations

import pandas as pd

from . import config as C


class QualiteBloquante(Exception):
    pass


def _r(code, source, dimension, selecteur, predicat, seuil, observe, ok, decision_si_ko):
    statut = "OK" if ok else decision_si_ko
    return {"regle": code, "source": source, "dimension": dimension, "selecteur": selecteur,
            "predicat": predicat, "seuil": seuil, "observe": observe, "statut": statut}


def controler(inc: pd.DataFrame, mdf: pd.DataFrame, artif_c: pd.DataFrame,
              artif_d: pd.DataFrame, mos: pd.DataFrame | None) -> pd.DataFrame:
    res = []

    # RQ1 — BDIFF : complétude des champs de jointure + cohérence département / INSEE
    cles = ["annee", "numero", "code_dep", "code_insee", "date_alerte_locale"]
    n_vides = int(inc[cles].isna().any(axis=1).sum())
    incoherents = int((inc["code_insee"].str[:2] != inc["code_dep"]).sum())
    res.append(_r("RQ1", "BDIFF", "Complétude (champs requis) + cohérence", "toutes les lignes",
                  "Année, Numéro, Département, INSEE, date non vides et date lisible ; "
                  "2 premiers caractères INSEE = département",
                  "100 % (clés de jointure)",
                  f"{n_vides} ligne(s) incomplète(s), {incoherents} incohérence(s) sur {len(inc)}",
                  n_vides == 0 and incoherents == 0, "BLOQUANT"))

    # RQ2 — MDF : grille département × jour complète, sans doublon, niveaux 1-4
    m = mdf[mdf["est_idf"]]
    attendu = m.groupby("annee")["jour_publication"].nunique() * len(C.DEPARTEMENTS_IDF)
    present = m.groupby("annee").size()
    doublons = int(m.duplicated(["code_dep", "jour_publication"]).sum())
    hors = int((~m["niveau_j1"].isin([1, 2, 3, 4]) | ~m["niveau_j2"].isin([1, 2, 3, 4])).sum())
    detail = ", ".join(f"{a}: {present[a]}/{attendu[a]}" for a in attendu.index)
    res.append(_r("RQ2", "Météo des forêts", "Complétude (couverture) + validité",
                  "8 départements IDF, tous les jours de publication",
                  "1 ligne par département et par jour ; niveaux dans {1,2,3,4}",
                  "100 % de la grille, 0 doublon",
                  f"{detail} ; {doublons} doublon(s) ; {hors} niveau(x) hors échelle",
                  bool((present == attendu).all()) and doublons == 0 and hors == 0, "BLOQUANT"))

    # RQ3 — BDIFF : unicité de la clé composite
    dup_num = int(inc["numero"].duplicated().sum())
    dup_cle = int(inc.duplicated(["annee", "numero"]).sum())
    res.append(_r("RQ3", "BDIFF", "Unicité", "toutes les lignes",
                  "(Année, Numéro) unique", "100 % d'unicité",
                  f"{dup_cle} doublon(s) sur (Année, Numéro) ; {dup_num} sur Numéro seul (non utilisé)",
                  dup_cle == 0, "BLOQUANT"))

    # RQ4 — BDIFF : complétude des champs descriptifs (facultatifs)
    taux = {c: inc[c].notna().mean() for c in ["nature", "precision_surfaces",
                                               "deces_ou_batiments_touches", "precision_donnee"]}
    res.append(_r("RQ4", "BDIFF", "Complétude (champs facultatifs)",
                  "Nature, Précision des surfaces, Décès/bâtiments, Précision de la donnée",
                  "taux de remplissage mesuré, aucun vide remplacé par 0",
                  "aucun minimum (champs facultatifs) — mesuré à chaque exécution",
                  " ; ".join(f"{k} {v:.1%}" for k, v in taux.items()) + " ; Type de peuplement 0 %",
                  False, "TOLÉRÉ"))

    # RQ5 — MOS : géométries vides
    if mos is not None:
        part = 1 - mos["geo_shape_present"].mean()
        res.append(_r("RQ5", "MOS", "Complétude (géométrie)", "Geo Shape, toutes les lignes",
                      "géométrie présente", f"≤ {C.SEUIL_ALERTE_GEOMETRIE_MOS:.0%} de vides (profil : 0,72 %)",
                      f"{int((~mos['geo_shape_present']).sum())} vide(s) / {len(mos)} = {part:.2%}",
                      part <= C.SEUIL_ALERTE_GEOMETRIE_MOS, "ALERTE"))

        # RQ6 — MOS : l'extrait ne contient que des « Bois ou forêts » 2025
        non_foret = int((mos["mos2025"] != 1).sum())
        res.append(_r("RQ6", "MOS", "Cohérence (périmètre de l'extrait)", "mos2025 / Poste 2025",
                      "toutes les lignes = poste 1 « Bois ou forêts » (extrait filtré, D-009)",
                      "100 %", f"{non_foret} ligne(s) hors poste 1 sur {len(mos)}",
                      non_foret == 0, "ALERTE"))
    else:
        res.append(_r("RQ5-6", "MOS", "Présence", "fichier MOS", "fichier présent dans data/raw",
                      "présent", "absent (voir data/raw/README.md)", False, "ALERTE"))

    # RQ7 — Référentiel : chaque commune touchée existe dans le référentiel communal
    communes_ref = set(artif_c["code_insee"])
    manquantes = sorted(set(inc.loc[inc["est_idf"], "code_insee"]) - communes_ref)
    res.append(_r("RQ7", "BDIFF × artificialisation", "Intégrité référentielle",
                  "codes INSEE des incendies IDF",
                  "code présent dans artif-commune (référentiel communal 2021)",
                  "100 %", f"{len(manquantes)} code(s) absent(s) {manquantes[:5]}",
                  len(manquantes) == 0, "ALERTE"))

    # RQ8 — Bornes physiques
    surf_cols = [c for c in inc.columns if c.endswith("_m2")]
    neg = int((inc[surf_cols] < 0).sum().sum())
    pct = pd.concat([artif_c["pourcent_artif_1"], artif_c["pourcent_artif_2"],
                     artif_d["pourcent_artif_1"], artif_d["pourcent_artif_2"]])
    hors_pct = int(((pct < 0) | (pct > 100)).sum())
    flux_neg = int((artif_c["flux_surface_m2"] < 0).sum())
    res.append(_r("RQ8", "BDIFF, artificialisation", "Validité (bornes)",
                  "surfaces et pourcentages", "surfaces ≥ 0 ; pourcentages dans [0 ; 100] "
                  "(flux négatifs autorisés)", "0 valeur hors borne",
                  f"{neg} surface(s) < 0 ; {hors_pct} % hors borne ; {flux_neg} flux négatif(s) conservé(s)",
                  neg == 0 and hors_pct == 0, "BLOQUANT"))

    # RQ9 — Cohérence interne BDIFF : surface forêt ≤ surface parcourue
    sub = inc.dropna(subset=["surface_foret_m2", "surface_parcourue_m2"])
    incoh = int((sub["surface_foret_m2"] > sub["surface_parcourue_m2"]).sum())
    res.append(_r("RQ9", "BDIFF", "Cohérence interne", "lignes avec les deux surfaces",
                  "surface forêt ≤ surface parcourue", "0 ligne incohérente",
                  f"{incoh} incohérence(s) sur {len(sub)} lignes contrôlables", incoh == 0, "ALERTE"))

    # RQ10 — Recouvrement temporel BDIFF × MDF (information pour Q3)
    fen = mdf[mdf["est_idf"]].groupby("annee")["date_validite_j1"].agg(["min", "max"])
    dans = 0
    for a, (dmin, dmax) in fen.iterrows():
        dans += int(((inc["date"] >= dmin) & (inc["date"] <= dmax)).sum())
    annees_communes = sorted(int(a) for a in set(fen.index) & set(inc["annee"].dropna().astype(int)))
    res.append(_r("RQ10", "BDIFF × MDF", "Recouvrement temporel", "dates de validité J+1 vs dates d'alerte",
                  "au moins une saison commune", "≥ 1 saison",
                  f"saisons communes : {annees_communes} ; {dans} incendie(s) dans les fenêtres MDF",
                  len(annees_communes) >= 1, "ALERTE"))

    return pd.DataFrame(res)


def verifier_bloquants(rapport: pd.DataFrame) -> None:
    bloq = rapport[rapport["statut"] == "BLOQUANT"]
    if len(bloq):
        raise QualiteBloquante("Règle(s) bloquante(s) en échec : " + ", ".join(bloq["regle"]))
