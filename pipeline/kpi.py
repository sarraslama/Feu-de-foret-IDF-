"""Calcul des indicateurs (kpi/01_diagnostic_objectifs.md) à partir des tables du mart.

Chaque fonction renvoie une table ; run_pipeline.py les écrit dans kpi/resultats/.
"""
from __future__ import annotations

import pandas as pd

from . import config as C


# ------------------------------------------------------------------- Q1 territoires
def q1_communes(fi: pd.DataFrame, dc: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    f = fi[fi["code_dep"] == dep]
    g = f.groupby(["code_insee"]).agg(nb_incendies=("id_incendie", "size"),
                                      surface_brulee_ha=("surface_parcourue_ha", "sum"),
                                      dernier_incendie=("date", "max"))
    cols = ["code_insee", "nom_commune", "surface_commune_ha", "pourcent_artif_2021"]
    if "surface_foret_2025_ha" in dc:
        cols += ["surface_foret_2025_ha", "part_foret_2025_pct"]
    g = g.reset_index().merge(dc[cols], on="code_insee", how="left")
    g["part_des_incendies_pct"] = 100 * g["nb_incendies"] / g["nb_incendies"].sum()
    if "surface_foret_2025_ha" in g:
        g["incendies_pour_1000_ha_foret"] = 1000 * g["nb_incendies"] / g["surface_foret_2025_ha"].where(
            g["surface_foret_2025_ha"] > 0)
    g = g.sort_values(["nb_incendies", "surface_brulee_ha"], ascending=False).reset_index(drop=True)
    g["rang"] = g.index + 1
    g["part_cumulee_pct"] = g["part_des_incendies_pct"].cumsum()
    return g


def q1_profil_touchees(dc: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    """Comparaison des communes touchées / non touchées (médianes)."""
    d = dc[dc["code_dep"] == dep].copy()
    cols = [c for c in ["part_foret_2025_pct", "surface_foret_2025_ha", "pourcent_artif_2021",
                        "surface_commune_ha"] if c in d]
    out = d.groupby("a_connu_un_incendie")[cols].median().T
    out.columns = ["Médiane communes jamais touchées" if not c else "Médiane communes touchées"
                   for c in out.columns]
    out["nb_communes_touchees"] = int(d["a_connu_un_incendie"].sum())
    out["nb_communes_total"] = len(d)
    return out.reset_index(names="variable")


# --------------------------------------------------------------------- Q2 périodes
def q2_repartition(fi: pd.DataFrame, dep: str | None = C.DEPARTEMENT_FOCUS) -> dict[str, pd.DataFrame]:
    f = fi if dep is None else fi[fi["code_dep"] == dep]
    n = len(f)
    out = {}
    for nom, col in [("mois", "mois"), ("tranche_horaire", "tranche_horaire"), ("heure", "heure"),
                     ("jour_semaine", "jour_semaine"), ("annee", "annee")]:
        t = f.groupby(col).agg(nb_incendies=("id_incendie", "size"),
                               surface_brulee_ha=("surface_parcourue_ha", "sum")).reset_index()
        t["part_pct"] = 100 * t["nb_incendies"] / n
        if col == "jour_semaine":
            t.insert(1, "nom_jour", t[col].map(dict(enumerate(
                ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]))))
        out[nom] = t
    return out


def q2_hors_saison_mdf(fi: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    f = fi[fi["code_dep"] == dep]
    juin_sept = f["mois"].between(6, 9)
    return pd.DataFrame([{
        "perimetre": dep, "nb_incendies": len(f),
        "nb_juin_septembre": int(juin_sept.sum()),
        "nb_hors_juin_septembre": int((~juin_sept).sum()),
        "part_hors_saison_mdf_pct": 100 * (~juin_sept).mean(),
        "nb_mars_mai": int(f["mois"].between(3, 5).sum()),
    }])


# ------------------------------------------------------------- Q3 faux positifs / négatifs
def q3_confusion(fj: pd.DataFrame, fi: pd.DataFrame, deps=(C.DEPARTEMENT_FOCUS,)) -> pd.DataFrame:
    """Matrices de confusion au grain département × jour, par saison, horizon et seuil.

    - Vrai positif (VP)  : jour en alerte (niveau ≥ N) avec ≥ 1 feu recensé
    - Faux positif (FP)  : jour en alerte sans feu recensé
    - Faux négatif (FN)  : jour sous le seuil avec ≥ 1 feu recensé
    - Vrai négatif (VN)  : jour sous le seuil sans feu
    Indicateur principal (fiche K3) : part des feux survenus un jour sous le seuil.
    """
    lignes = []
    base = fj[fj["evaluable"] & fj["code_dep"].isin(deps)]
    for annee in [*sorted(base["annee"].unique()), "Total"]:
        b = base if annee == "Total" else base[base["annee"] == annee]
        for horizon, col in [("J+1", "niveau_prevu_j1"), ("J+2", "niveau_prevu_j2")]:
            bb = b.dropna(subset=[col])
            for seuil in C.SEUILS_TESTES:
                alerte = bb[col] >= seuil
                feu = bb["feu_recense"]
                vp, fp = int((alerte & feu).sum()), int((alerte & ~feu).sum())
                fn, vn = int((~alerte & feu).sum()), int((~alerte & ~feu).sum())
                feux_total = int(bb["nb_incendies"].sum())
                feux_sous = int(bb.loc[~alerte, "nb_incendies"].sum())
                lignes.append({
                    "departements": "+".join(deps), "saison": annee, "horizon": horizon,
                    "seuil_niveau": seuil, "jours": len(bb), "jours_en_alerte": vp + fp,
                    "jours_avec_feu": vp + fn, "VP": vp, "FP": fp, "FN": fn, "VN": vn,
                    "nb_feux": feux_total, "nb_feux_jour_sous_seuil": feux_sous,
                    "taux_feux_jour_sous_seuil_pct": 100 * feux_sous / feux_total if feux_total else None,
                    "part_jours_alerte_sans_feu_pct": 100 * fp / (vp + fp) if (vp + fp) else None,
                    "sensibilite_jours_pct": 100 * vp / (vp + fn) if (vp + fn) else None,
                    "specificite_jours_pct": 100 * vn / (vn + fp) if (vn + fp) else None,
                    "lisible_volume_suffisant": feux_total >= C.VOLUME_MINIMAL_FEUX,
                    # Jeu collectif v0 (kpi/01_diagnostic_objectifs_collectif_V0.md)
                    "I1_jours_feu_sous_seuil_pct": 100 * fn / (vp + fn) if (vp + fn) else None,
                    "G1_jours_signales_sans_feu_pct": 100 * fp / (vp + fp) if (vp + fp) else None,
                    "G2_part_jours_signales_pct": 100 * (vp + fp) / len(bb) if len(bb) else None,
                })
    return pd.DataFrame(lignes)


def q3_feux_par_niveau(fi: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    f = fi[(fi["code_dep"] == dep) & fi["couvert_par_mdf"]]
    t = f.groupby(["annee", "niveau_mdf_prevu_j1"]).agg(
        nb_incendies=("id_incendie", "size"), surface_brulee_ha=("surface_parcourue_ha", "sum"))
    return t.reset_index()


# --------------------------------------------------------------- Q4 scénarios de ciblage
def q4_scenarios(fi: pd.DataFrame, q1: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    """Part des feux (2006-2025) qu'un dispositif ciblé aurait « couverts ».

    Le ciblage combine K communes prioritaires (rang Q1), une fenêtre de mois et un créneau
    horaire. C'est un ordre de grandeur rétrospectif, pas une optimisation budgétaire.
    """
    f = fi[fi["code_dep"] == dep]
    n = len(f)
    lignes = []
    mois_opts = {"Toute l'année": range(1, 13), "Mars-septembre": range(3, 10),
                 "Avril-août": range(4, 9), "Juin-septembre (saison MDF)": range(6, 10)}
    heures_opts = {"24 h/24": (0, 24), "10h-20h": (10, 20), "12h-19h": (12, 19)}
    for k in [1, 5, 10, 20, None]:
        communes = set(q1["code_insee"] if k is None else q1.nsmallest(k, "rang")["code_insee"])
        for lm, mois in mois_opts.items():
            for lh, (h0, h1) in heures_opts.items():
                sel = f["code_insee"].isin(communes) & f["mois"].isin(list(mois)) & \
                      f["heure"].between(h0, h1 - 1)
                lignes.append({"communes_ciblees": "Toutes" if k is None else f"Top {k}",
                               "nb_communes": len(communes), "mois": lm, "creneau": lh,
                               "heures_par_jour": h1 - h0, "nb_mois": len(mois),
                               "feux_couverts": int(sel.sum()),
                               "part_feux_couverts_pct": 100 * sel.sum() / n,
                               "surface_couverte_pct": 100 * f.loc[sel, "surface_parcourue_ha"].sum()
                               / f["surface_parcourue_ha"].sum()})
    t = pd.DataFrame(lignes)
    # « effort » relatif = part du temps × part des communes surveillées
    t["effort_relatif_temps_pct"] = 100 * (t["nb_mois"] / 12) * (t["heures_par_jour"] / 24)
    return t
