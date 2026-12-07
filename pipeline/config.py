"""Paramètres centralisés du pipeline Feux de forêt — Île-de-France / SDIS 77.

Toute valeur qui change un résultat (seuil, périmètre, fuseau) est déclarée ici,
une seule fois, et renvoie à sa décision dans docs/journal-des-decisions.md.
"""
from pathlib import Path

# --- Arborescence -----------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
MART = ROOT / "data" / "mart"
DOCS_QUALITE = ROOT / "docs" / "qualite"
KPI_RESULTATS = ROOT / "kpi" / "resultats"

# --- Fichiers bruts (noms exacts tels que reçus) ----------------------------
F_INCENDIES = RAW / "Incendies.csv"
F_MDF = {2024: RAW / "mdf_2024.csv", 2025: RAW / "mdf_2025.csv", 2026: RAW / "mdf_2026.csv"}
F_ARTIF_COMMUNE = RAW / "artif-commune.csv"
F_ARTIF_DEPARTEMENT = RAW / "artif-departement.csv"
F_MOS = RAW / "mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv"

# --- Périmètre (décision D-001) ---------------------------------------------
DEPARTEMENTS_IDF = ["75", "77", "78", "91", "92", "93", "94", "95"]
DEPARTEMENT_FOCUS = "77"  # SDIS 77 = commanditaire

# --- Fuseau horaire (décision D-004) ----------------------------------------
TZ = "Europe/Paris"

# --- Météo des forêts (décisions D-003, D-006, D-007) -----------------------
# Bulletin publié vers 17 h : niveau_j1 vaut pour le lendemain, niveau_j2 pour le surlendemain.
DECALAGE_J1_JOURS = 1
DECALAGE_J2_JOURS = 2
NIVEAUX_MDF = {1: "Faible (vert)", 2: "Modéré (jaune)", 3: "Élevé (orange)", 4: "Très élevé (rouge)"}
SEUILS_TESTES = [2, 3, 4]  # un jour est "en alerte" si niveau >= seuil
SEUIL_REFERENCE = 3        # "danger élevé" = niveau 3 (orange) ou plus

# --- Tranches horaires (Q2, décision D-012) --------------------------------
TRANCHES_HORAIRES = [(0, 6, "Nuit (0h-6h)"), (6, 12, "Matin (6h-12h)"),
                     (12, 18, "Après-midi (12h-18h)"), (18, 24, "Soirée (18h-24h)")]

# --- Qualité ----------------------------------------------------------------
SEUIL_ALERTE_GEOMETRIE_MOS = 0.01   # RQ5 : 1 % de géométries vides toléré (profil : 0,72 %)
VOLUME_MINIMAL_FEUX = 10            # garde-fou : sous 10 feux, un taux n'est pas lu
