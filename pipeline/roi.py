"""ROI prévisionnel du pilote de surveillance 2027 (dossier : kpi/05_dossier_roi.md).

Deux parties :
- l'exposition historique du créneau ciblé, calculée sur la couche analytique (data/mart) ;
- un modèle de coûts et de bénéfices dont les paramètres sont des hypothèses ou des
  valeurs sourcées, listées dans PARAMETRES avec leur statut.

Le ROI est prévisionnel : le pilote n'a pas eu lieu, aucun effet n'est mesuré.
"""
from __future__ import annotations

from datetime import date, timedelta

import pandas as pd

from . import config as C

# --------------------------------------------------------------------------- périmètre du pilote
COMMUNE_PILOTE = "77186"          # Fontainebleau : 150 des 293 feux du 77 (2012-2025)
MOIS_PILOTE = (4, 8)              # avril à août inclus
HEURES_PILOTE = (12, 18)          # première alerte entre 12 h et 18 h (18 h exclue)
JOURS_PILOTE = (2, 6)             # mercredi et dimanche (0 = lundi)
NB_TEMOINS = 9                    # communes classées 2 à 10 dans le 77 = groupe de comparaison
SAISONS_REFERENCE = (2012, 2025)  # premier et dernier feu recensé dans le 77
HORIZON = (2027, 2028, 2029)      # trois saisons

# --------------------------------------------------------------------------- valeurs sourcées
# Indemnité horaire de base des sapeurs-pompiers volontaires, arrêté du 29 septembre 2026
# (JO du 2 octobre 2026), en vigueur au 1er novembre 2026.
INDEMNITE_SPV = {"officier": 13.21, "sous-officier": 10.63, "caporal": 9.42, "sapeur": 8.77}
# Valeur d'un hectare de forêt brûlé selon l'ONF (sécurisation, repeuplement, carbone),
# citée par UFC-Que Choisir. Source secondaire.
VALEUR_HECTARE = 8550.0

# --------------------------------------------------------------------------- hypothèses
# Statut de chaque paramètre : « sourcé », « calculé » ou « hypothèse ».
PARAMETRES = {
    #                       prudent  central  optimiste  statut
    "agents_par_equipe":    (2,      2,       2,         "hypothèse"),
    "heures_par_jour":      (6,      6,       6,         "calculé (créneau 12 h-18 h)"),
    "cout_agent_h":         (38.0,   25.0,    round((INDEMNITE_SPV["sous-officier"] + INDEMNITE_SPV["caporal"]) / 2, 2),
                             "optimiste sourcé (SPV), central et prudent hypothèses"),
    "cout_vehicule_h":      (25.0,   20.0,    15.0,      "hypothèse"),
    "taux_encadrement_h":   (45.0,   40.0,    30.0,      "hypothèse"),
    "heures_preparation":   (48,     40,      32,        "hypothèse (coût initial)"),
    "heures_coordination":  (40,     32,      24,        "hypothèse (par saison)"),
    "heures_bilan":         (24,     20,      12,        "hypothèse (par saison)"),
    "saisie_h_par_jour":    (0.25,   0.25,    0.25,      "hypothèse (coût caché : journal de mission)"),
    "effet":                (0.0,    0.10,    0.25,      "hypothèse critique"),
    "cout_intervention":    (300.0,  600.0,   1200.0,    "hypothèse (coût SDIS non fourni)"),
}
SCENARIOS = {"Prudent": 0, "Central": 1, "Optimiste": 2}


def parametres(scenario: str = "Central") -> dict:
    i = SCENARIOS[scenario]
    return {k: v[i] for k, v in PARAMETRES.items()}


def jours_pilote(annee: int = 2027) -> int:
    """Nombre de jours de surveillance dans la saison (calendrier)."""
    d, fin, n = date(annee, MOIS_PILOTE[0], 1), date(annee, MOIS_PILOTE[1] + 1, 1), 0
    while d < fin:
        n += d.weekday() in JOURS_PILOTE
        d += timedelta(days=1)
    return n


def _dans_creneau(f: pd.DataFrame, tous_les_jours: bool = False) -> pd.Series:
    m = f["mois"].between(*MOIS_PILOTE) & (f["heure"] >= HEURES_PILOTE[0]) & (f["heure"] < HEURES_PILOTE[1])
    return m if tous_les_jours else m & f["jour_semaine"].isin(JOURS_PILOTE)


def communes_temoins(fi: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> list[str]:
    rang = fi[fi["code_dep"] == dep].groupby("code_insee").size().sort_values(ascending=False)
    return [c for c in rang.index if c != COMMUNE_PILOTE][:NB_TEMOINS]


def exposition(fi: pd.DataFrame, dep: str = C.DEPARTEMENT_FOCUS) -> pd.DataFrame:
    """Feux et surfaces du créneau, par saison, pour la commune pilote et le groupe témoin."""
    f = fi[fi["code_dep"] == dep]
    groupes = {"pilote": f[f["code_insee"] == COMMUNE_PILOTE],
               "temoins": f[f["code_insee"].isin(communes_temoins(fi, dep))]}
    lignes = []
    for annee in range(SAISONS_REFERENCE[0], SAISONS_REFERENCE[1] + 1):
        ligne = {"annee": annee}
        for nom, g in groupes.items():
            g = g[g["annee"] == annee]
            c, c_tous = _dans_creneau(g), _dans_creneau(g, tous_les_jours=True)
            ligne |= {f"{nom}_feux": len(g), f"{nom}_feux_creneau": int(c.sum()),
                      f"{nom}_feux_creneau_tous_jours": int(c_tous.sum()),
                      f"{nom}_surface_creneau_ha": g.loc[c, "surface_parcourue_ha"].sum()}
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def couts(p: dict, jours: int) -> dict:
    h_equipe = jours * p["heures_par_jour"]
    recurrent = {
        "Personnel de surveillance": h_equipe * p["agents_par_equipe"] * p["cout_agent_h"],
        "Véhicule et fonctionnement": h_equipe * p["cout_vehicule_h"],
        "Coordination": p["heures_coordination"] * p["taux_encadrement_h"],
        "Mesure et bilan": p["heures_bilan"] * p["taux_encadrement_h"],
        "Saisie des journaux de mission (caché)": jours * p["saisie_h_par_jour"] * p["taux_encadrement_h"],
    }
    return {"initial": p["heures_preparation"] * p["taux_encadrement_h"], "recurrent": recurrent,
            "recurrent_total": sum(recurrent.values()), "heures_equipe": h_equipe}


def valeur_feu_evite(p: dict, ha_par_feu: float) -> float:
    """Coût évité par feu : intervention évitée + surface évitée valorisée (ONF)."""
    return p["cout_intervention"] + ha_par_feu * VALEUR_HECTARE


def taux_de_base(expo: pd.DataFrame) -> tuple[float, float]:
    """Feux par saison dans le créneau et surface moyenne par feu (référence 2012-2025)."""
    n = expo["pilote_feux_creneau"].sum()
    return n / len(expo), expo["pilote_surface_creneau_ha"].sum() / n


def echeancier(p: dict, expo: pd.DataFrame, jours: int | None = None) -> pd.DataFrame:
    jours = jours or jours_pilote(HORIZON[0])
    c = couts(p, jours)
    feux, ha = taux_de_base(expo)
    benef = p["effet"] * feux * valeur_feu_evite(p, ha)
    lignes, cumul = [], 0.0
    for i, annee in enumerate(HORIZON):
        cout = c["recurrent_total"] + (c["initial"] if i == 0 else 0)
        cumul += benef - cout
        lignes.append({"saison": annee, "cout": cout, "benefice": benef, "flux_net": benef - cout,
                       "cumul_net": cumul})
    return pd.DataFrame(lignes)


def scenarios(expo: pd.DataFrame) -> pd.DataFrame:
    feux, ha = taux_de_base(expo)
    lignes = []
    for nom in SCENARIOS:
        p = parametres(nom)
        e = echeancier(p, expo)
        cout, benef = e["cout"].sum(), e["benefice"].sum()
        retour = e.loc[e["cumul_net"] >= 0, "saison"]
        lignes.append({"scenario": nom, "effet_pct": 100 * p["effet"],
                       "cout_initial": couts(p, jours_pilote())["initial"],
                       "cout_recurrent_saison": couts(p, jours_pilote())["recurrent_total"],
                       "cout_total_3_saisons": cout,
                       "feux_evites_3_saisons": p["effet"] * feux * len(HORIZON),
                       "valeur_par_feu_evite": valeur_feu_evite(p, ha),
                       "benefice_3_saisons": benef,
                       "roi_pct": 100 * (benef - cout) / cout,
                       "delai_de_retour": int(retour.iloc[0]) if len(retour) else None,
                       "hectares_a_eviter_pour_rentabilite": cout / VALEUR_HECTARE})
    return pd.DataFrame(lignes)


def plafond(expo: pd.DataFrame) -> pd.DataFrame:
    """Bénéfice maximal : tous les feux historiques du créneau évités (effet = 100 %)."""
    feux, ha = taux_de_base(expo)
    lignes = []
    for nom in SCENARIOS:
        p = parametres(nom) | {"effet": 1.0}
        e = echeancier(p, expo)
        lignes.append({"scenario_couts": nom, "feux_evites_3_saisons": feux * len(HORIZON),
                       "hectares_evites_3_saisons": feux * ha * len(HORIZON),
                       "benefice_max_3_saisons": e["benefice"].sum(), "cout_total_3_saisons": e["cout"].sum(),
                       "roi_max_pct": 100 * (e["benefice"].sum() - e["cout"].sum()) / e["cout"].sum()})
    return pd.DataFrame(lignes)


def sensibilite(expo: pd.DataFrame) -> pd.DataFrame:
    """Un paramètre à la fois, depuis le scénario central."""
    base = parametres("Central")
    feux, ha = taux_de_base(expo)
    variations = {
        "effet": [0.0, 0.10, 0.25, 0.50, 1.0],
        "cout_intervention": [300.0, 600.0, 1200.0, 5000.0],
        "valeur_par_feu_evite": [1_000.0, 10_000.0, 50_000.0, 100_000.0, 200_000.0],
        "cout_agent_h": [base["cout_agent_h"], 10.03, 38.0],
        "agents_par_equipe": [1, 2, 3],
    }
    lignes = []
    for param, valeurs in variations.items():
        for v in valeurs:
            p = dict(base)
            if param == "valeur_par_feu_evite":
                # on remplace la valeur d'un feu évité (cas d'un feu plus grave que la moyenne)
                p["cout_intervention"], h = v, 0.0
            else:
                p[param], h = v, ha
            c = couts(p, jours_pilote())
            cout = c["initial"] + c["recurrent_total"] * len(HORIZON)
            benef = p["effet"] * feux * len(HORIZON) * (p["cout_intervention"] + h * VALEUR_HECTARE)
            lignes.append({"parametre": param, "valeur": v, "cout_total_3_saisons": cout,
                           "benefice_3_saisons": benef, "roi_pct": 100 * (benef - cout) / cout,
                           "decision_rentable": benef >= cout})
    return pd.DataFrame(lignes)
