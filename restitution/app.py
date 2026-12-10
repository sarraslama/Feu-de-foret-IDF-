"""Tableau de bord Feux de forêt Île-de-France — SDIS 77.

Lancement (depuis la racine du dépôt) :
    pip install -r restitution/requirements.txt
    streamlit run restitution/app.py

Lit uniquement les tables du modèle en étoile (data/mart/), produites par run_pipeline.py.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import sys

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

RACINE = Path(__file__).resolve().parents[1]
MART = RACINE / "data" / "mart"
sys.path.insert(0, str(RACINE))
from pipeline import roi  # noqa: E402  (modèle de coûts partagé avec run_pipeline.py)
MOIS = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
ROUGE, GRIS, ORANGE = "#B4442C", "#9A9A9A", "#E08A2C"
# Échelle de la carte : commence par un orange soutenu (et non par un quasi-blanc)
# pour que les communes avec un seul feu restent visibles sur le fond de carte.
ECHELLE_CARTE = [[0, "#F5A623"], [0.35, "#E0582C"], [0.7, "#B4442C"], [1, "#5C1408"]]
# Couleurs officielles des niveaux de la Météo des forêts
NIVEAUX_MDF = {1: ("Faible", "#4CAF50"), 2: ("Modéré", "#F2C94C"), 3: ("Élevé", "#F2994A"),
               4: ("Très élevé", "#D62828")}
VOLUME_MIN = 10  # garde-fou K4 : sous 10 feux, un taux n'est pas interprété

st.set_page_config(page_title="Feux de forêt IDF — SDIS 77", page_icon="🔥", layout="wide")


# --------------------------------------------------------------------------- données
@st.cache_data
def charger():
    txt = {"code_insee": str, "code_dep": str, "numero": str, "id_incendie": str, "epci_code": str}
    fi = pd.read_csv(MART / "fait_incendies.csv", dtype=txt, parse_dates=["date", "date_heure_alerte"])
    fj = pd.read_csv(MART / "fait_jour_departement.csv", dtype=txt, parse_dates=["date"])
    dc = pd.read_csv(MART / "dim_commune.csv", dtype=txt)
    dd = pd.read_csv(MART / "dim_departement.csv", dtype=txt)
    return fi, fj, dc, dd


def pct(x: float | None) -> str:
    return "—" if x is None or pd.isna(x) else f"{x:.1%}".replace(".", ",")


def nb(x: float, dec: int = 0) -> str:
    return f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")


fi_all, fj_all, dc_all, dd = charger()
noms_dep = dict(zip(dd["code_dep"], dd["nom_dep"]))

# --------------------------------------------------------------------------- barre latérale
st.sidebar.title("🔥 Feux de forêt IDF")
st.sidebar.caption("Commanditaire : SDIS 77 · Sources : BDIFF, Météo des forêts, MOS, artificialisation")
page = st.sidebar.radio("Page", ["1. Où ?", "2. Quand ?", "3. L'indice Météo des forêts",
                                 "4. Où et quand cibler ?", "5. Recommandation et ROI", "6. Limites"])
st.sidebar.divider()
choix_dep = st.sidebar.selectbox(
    "Département", ["77"] + [c for c in dd["code_dep"] if c != "77"] + ["Île-de-France (8 dép.)"],
    format_func=lambda c: c if c.startswith("Île") else f"{c} — {noms_dep.get(c, '')}")
deps = list(dd["code_dep"]) if choix_dep.startswith("Île") else [choix_dep]
annees = st.sidebar.slider("Années (feux)", 2006, 2025, (2006, 2025))

fi = fi_all[fi_all["code_dep"].isin(deps) & fi_all["annee"].between(*annees)]
dc = dc_all[dc_all["code_dep"].isin(deps)]
libelle_zone = "l'Île-de-France" if len(deps) > 1 else noms_dep.get(deps[0], deps[0])

if fi.empty and page not in ("5. Recommandation et ROI", "6. Limites"):
    st.warning(f"Aucun incendie recensé pour {libelle_zone} sur {annees[0]}-{annees[1]}.")


# ================================================================ 1. OÙ ? (Q1)
if page == "1. Où ?":
    st.title(f"Q1 — Où les feux surviennent-ils ? ({libelle_zone})")
    st.caption(f"Incendies recensés BDIFF {annees[0]}-{annees[1]} · surface boisée : MOS 2025")
    if not fi.empty:
        par_c = (fi.groupby(["code_insee", "nom_commune"])
                 .agg(nb_incendies=("id_incendie", "size"), surface_ha=("surface_parcourue_ha", "sum"))
                 .reset_index().sort_values(["nb_incendies", "surface_ha"], ascending=False))
        par_c["part"] = par_c["nb_incendies"] / par_c["nb_incendies"].sum()
        top = par_c.iloc[0]
        k = st.columns(4)
        k[0].metric("Incendies", nb(len(fi)))
        k[1].metric("Surface brûlée", f"{nb(fi['surface_parcourue_ha'].sum(), 1)} ha")
        k[2].metric("Communes touchées", nb(fi["code_insee"].nunique()))
        k[3].metric(f"Part de {top['nom_commune']}", pct(top["part"]))

        g, d = st.columns([1.1, 1])
        with g:
            n_top = st.slider("Nombre de communes affichées", 5, 20, 10)
            t = par_c.head(n_top).iloc[::-1]
            fig = px.bar(t, x="nb_incendies", y="nom_commune", orientation="h", text="nb_incendies",
                         color_discrete_sequence=[ROUGE],
                         labels={"nb_incendies": "Incendies", "nom_commune": ""},
                         hover_data={"surface_ha": ":.1f"})
            fig.update_layout(title=f"Les {n_top} communes les plus touchées "
                                    f"({pct(par_c.head(n_top)['part'].sum())} des feux)", height=460)
            st.plotly_chart(fig, width="stretch")
        with d:
            if "lat_centre_foret" in dc.columns:
                carte = par_c.merge(dc[["code_insee", "lat_centre_foret", "lon_centre_foret",
                                        "part_foret_2025_pct"]], on="code_insee").dropna(
                    subset=["lat_centre_foret"])
                fig = px.scatter_map(carte, lat="lat_centre_foret", lon="lon_centre_foret",
                                     size="nb_incendies", color="nb_incendies", size_max=35,
                                     color_continuous_scale=ECHELLE_CARTE, opacity=0.85,
                                     hover_name="nom_commune",
                                     hover_data={"nb_incendies": True, "surface_ha": ":.1f",
                                                 "part_foret_2025_pct": ":.0f",
                                                 "lat_centre_foret": False, "lon_centre_foret": False},
                                     zoom=7.3 if len(deps) == 1 else 7, height=460,
                                     labels={"nb_incendies": "Incendies", "surface_ha": "Surface (ha)",
                                             "part_foret_2025_pct": "Part boisée (%)"})
                fig.update_layout(title="Carte (point = centre des forêts de la commune)",
                                  map_style="carto-positron", margin=dict(l=0, r=0, t=40, b=0))
                st.plotly_chart(fig, width="stretch")

        st.subheader("Qu'est-ce qui caractérise les communes touchées ?")
        if "part_foret_2025_pct" in dc.columns:
            touchees = set(fi["code_insee"])
            p = dc.assign(statut=dc["code_insee"].isin(touchees).map(
                {True: "Touchées", False: "Jamais touchées"}))
            prof = p.groupby("statut").agg(
                communes=("code_insee", "size"),
                part_boisee_mediane=("part_foret_2025_pct", "median"),
                artificialisation_mediane=("pourcent_artif_2021", "median"),
                surface_mediane_ha=("surface_commune_ha", "median")).round(1)
            c1, c2 = st.columns([1, 1.2])
            c1.dataframe(prof, width="stretch")
            fig = px.box(p, x="statut", y="part_foret_2025_pct", color="statut", points=False,
                         color_discrete_map={"Touchées": ROUGE, "Jamais touchées": GRIS},
                         labels={"part_foret_2025_pct": "Part boisée de la commune (%)", "statut": ""})
            fig.update_layout(showlegend=False, height=320)
            c2.plotly_chart(fig, width="stretch")
            st.caption("Lecture : médianes par commune. Le MOS reçu ne contient que les forêts (D-009) ; "
                       "corrélation ne veut pas dire cause.")


# ================================================================ 2. QUAND ? (Q2)
elif page == "2. Quand ?":
    st.title(f"Q2 — Quand les feux sont-ils signalés ? ({libelle_zone})")
    st.caption("Heure de première alerte (proxy de l'heure de départ, D-011)")
    if not fi.empty:
        n = len(fi)
        k = st.columns(4)
        k[0].metric("Incendies", nb(n))
        k[1].metric("Entre 12 h et 18 h", pct(fi["heure"].between(12, 17).mean()))
        k[2].metric("D'avril à août", pct(fi["mois"].between(4, 8).mean()))
        k[3].metric("Hors saison Météo des forêts (oct.-mai)", pct((~fi["mois"].between(6, 9)).mean()))

        g, d = st.columns(2)
        m = fi.groupby("mois").size().reindex(range(1, 13), fill_value=0).reset_index(name="n")
        m["Mois"] = [MOIS[i - 1] for i in m["mois"]]
        m["Saison MDF"] = m["mois"].between(6, 9).map({True: "Couvert par la MDF", False: "Hors MDF"})
        fig = px.bar(m, x="Mois", y="n", color="Saison MDF", text="n",
                     color_discrete_map={"Couvert par la MDF": ROUGE, "Hors MDF": ORANGE},
                     labels={"n": "Incendies"}, title="Par mois")
        fig.update_layout(height=380, legend_title="")
        g.plotly_chart(fig, width="stretch")

        h = fi.groupby("heure").size().reindex(range(24), fill_value=0).reset_index(name="n")
        fig = px.bar(h, x="heure", y="n", color_discrete_sequence=[ROUGE],
                     labels={"heure": "Heure de première alerte", "n": "Incendies"}, title="Par heure")
        fig.update_layout(height=380, xaxis=dict(dtick=2))
        d.plotly_chart(fig, width="stretch")

        g, d = st.columns(2)
        j = fi.groupby("jour_semaine").size().reindex(range(7), fill_value=0).reset_index(name="n")
        j["Jour"] = [JOURS[i] for i in j["jour_semaine"]]
        fig = px.bar(j, x="Jour", y="n", color_discrete_sequence=[GRIS], labels={"n": "Incendies"},
                     title="Par jour de la semaine")
        fig.update_layout(height=340)
        g.plotly_chart(fig, width="stretch")
        a = fi.groupby("annee").size().reset_index(name="n")
        fig = px.bar(a, x="annee", y="n", color_discrete_sequence=[GRIS],
                     labels={"annee": "Année", "n": "Incendies"}, title="Par année")
        fig.update_layout(height=340)
        d.plotly_chart(fig, width="stretch")


# ================================================================ 3. INDICE MDF (Q3)
elif page == "3. L'indice Météo des forêts":
    st.title(f"Q3 — Le niveau Météo des forêts annonce-t-il les jours à feux ? ({libelle_zone})")
    c = st.columns(3)
    seuil = c[0].select_slider("Seuil de déclenchement N (alerte si niveau ≥ N)", [2, 3, 4], value=3)
    horizon = c[1].radio("Horizon de prévision", ["J+1", "J+2"], horizontal=True)
    saisons = c[2].multiselect("Saisons évaluées", [2024, 2025], default=[2024, 2025])
    col = "niveau_prevu_j1" if horizon == "J+1" else "niveau_prevu_j2"
    fj = fj_all[fj_all["code_dep"].isin(deps) & fj_all["evaluable"] & fj_all["annee"].isin(saisons)].dropna(
        subset=[col])
    if fj.empty:
        st.info("Choisissez au moins une saison.")
    else:
        alerte, feu = fj[col] >= seuil, fj["feu_recense"]
        vp, fp = int((alerte & feu).sum()), int((alerte & ~feu).sum())
        fn, vn = int((~alerte & feu).sum()), int((~alerte & ~feu).sum())
        nb_feux = int(fj["nb_incendies"].sum())
        i1 = fn / (vp + fn) if vp + fn else None
        g1 = fp / (vp + fp) if vp + fp else None
        g2 = (vp + fp) / len(fj)

        k = st.columns(4)
        k[0].metric("I1 · feu sous le seuil", pct(i1),
                    help="Part des jours avec feu où le niveau prévu était sous le seuil : FN / (VP + FN). KPI principal.")
        k[1].metric("G1 · alerte sans feu", pct(g1), help="Part des jours d'alerte sans feu recensé : FP / (VP + FP). Contrepoids de I1.")
        k[2].metric("G2 · jours en alerte", pct(g2), help="Part des jours où le dispositif serait déclenché : (VP + FP) / jours évalués")
        k[3].metric("Feux évalués", nb(nb_feux), help=f"{len(fj)} jours département × saison évalués")
        if nb_feux < VOLUME_MIN:
            st.warning(f"Moins de {VOLUME_MIN} feux : taux non interprétable (garde-fou K4).")

        g, d = st.columns([1, 1.2])
        mat = pd.DataFrame({"Feu recensé": [vp, fn], "Aucun feu": [fp, vn]},
                           index=[f"Alerte (niveau ≥ {seuil})", f"Pas d'alerte (niveau < {seuil})"])
        g.subheader("Matrice de confusion (jours)")
        g.dataframe(mat, width="stretch")
        g.caption(f"VP = {vp} · FP = {fp} · FN = {fn} · VN = {vn}. Grain : département × jour de validité.")

        par_niv = (fj.groupby(col).agg(jours=("date", "size"), jours_feu=("feu_recense", "sum"),
                                       feux=("nb_incendies", "sum")).reset_index())
        par_niv["Part des jours avec feu"] = par_niv["jours_feu"] / par_niv["jours"]
        fig = px.bar(par_niv, x=col, y="Part des jours avec feu", text="jours",
                     color_discrete_sequence=[ROUGE],
                     labels={col: f"Niveau prévu ({horizon})"},
                     title="Part des jours avec feu selon le niveau prévu (étiquette = nb de jours)")
        fig.update_layout(height=340, yaxis_tickformat=".0%", xaxis=dict(dtick=1))
        d.plotly_chart(fig, width="stretch")

        st.subheader("Chronologie : niveau prévu et jours avec feu")
        dep_chrono = deps[0] if len(deps) == 1 else "77"
        ch = fj_all[(fj_all["code_dep"] == dep_chrono) & fj_all["evaluable"]
                    & fj_all["annee"].isin(saisons)].dropna(subset=[col])
        annees = sorted(ch["annee"].unique())
        titres = []
        for a in annees:
            f = ch[(ch["annee"] == a) & ch["feu_recense"]]
            sous = int((f[col] < seuil).sum())
            titres.append(f"Saison {a} : {len(f)} jour(s) avec feu, dont {sous} sous le seuil")
        fig = make_subplots(rows=len(annees), cols=1, subplot_titles=titres, vertical_spacing=0.16)
        for i, a in enumerate(annees, start=1):
            ca = ch[ch["annee"] == a]
            fig.add_hrect(y0=seuil - 0.5, y1=4.5, fillcolor=GRIS, opacity=0.15, line_width=0, row=i, col=1)
            for niv, (lib, coul) in NIVEAUX_MDF.items():
                jours = ca[ca[col] == niv]
                fig.add_bar(x=jours["date"], y=jours[col], marker_color=coul, showlegend=False,
                            width=86_400_000 * 0.9, hovertemplate="%{x|%d/%m/%Y} : niveau %{y}<extra></extra>",
                            row=i, col=1)
            f = ca[ca["feu_recense"]]
            for masque, symbole, couleur in [(f[col] >= seuil, "circle", "black"), (f[col] < seuil, "x", ROUGE)]:
                g_ = f[masque]
                fig.add_scatter(x=g_["date"], y=g_[col] + 0.35, mode="markers", showlegend=False,
                                marker=dict(symbol=symbole, size=11, color=couleur),
                                customdata=g_[[col, "nb_incendies"]],
                                hovertemplate="%{x|%d/%m/%Y} : %{customdata[1]} feu(x), "
                                              "niveau prévu %{customdata[0]}<extra></extra>",
                                row=i, col=1)
            fig.add_hline(y=seuil - 0.5, line_dash="dash", line_color="black", line_width=1, row=i, col=1)
            fig.update_yaxes(range=[0, 4.6], tickvals=[1, 2, 3, 4],
                             ticktext=[f"{n} {lib}" for n, (lib, _) in NIVEAUX_MDF.items()], row=i, col=1)
            fig.update_xaxes(tickformat="%d %b", dtick="M1", row=i, col=1)
        # Légende complète, même si un niveau n'apparaît pas dans la saison affichée
        for niv, (lib, coul) in NIVEAUX_MDF.items():
            fig.add_scatter(x=[None], y=[None], mode="markers", name=f"Niveau {niv} · {lib}",
                            marker=dict(symbol="square", size=12, color=coul))
        fig.add_scatter(x=[None], y=[None], mode="markers", name=f"Zone d'alerte (niveau ≥ {seuil})",
                        marker=dict(symbol="square", size=12, color=GRIS, opacity=0.4))
        fig.add_scatter(x=[None], y=[None], mode="markers", name="Jour avec feu, alerte déclenchée",
                        marker=dict(symbol="circle", size=11, color="black"))
        fig.add_scatter(x=[None], y=[None], mode="markers", name="Jour avec feu, sans alerte",
                        marker=dict(symbol="x", size=11, color=ROUGE))
        fig.update_layout(height=260 * len(annees) + 60, barmode="overlay", bargap=0, plot_bgcolor="white",
                          legend=dict(orientation="h", y=-0.12), margin=dict(t=40))
        st.plotly_chart(fig, width="stretch")
        st.caption(f"Département {dep_chrono} · chaque barre = un jour, colorée selon le niveau prévu ({horizon}) · "
                   f"zone grisée = alerte (niveau ≥ {seuil}) · symbole au-dessus d'une barre = jour avec au moins un feu recensé. "
                   "Saison 2026 non évaluable (incendies 2026 non encore publiés, D-006).")


# ================================================================ 4. CIBLER (Q4)
elif page == "4. Où et quand cibler ?":
    st.title(f"Q4 — Quel ciblage couvre le plus de feux pour le moins d'effort ? ({libelle_zone})")
    st.caption("Simulation rétrospective sur les feux recensés. L'effort est une part du temps, pas un coût (D-015).")
    if not fi.empty:
        c = st.columns(3)
        mois = c[0].select_slider("Mois surveillés", options=list(range(1, 13)), value=(3, 9),
                                  format_func=lambda m: MOIS[m - 1])
        heures = c[1].slider("Créneau horaire", 0, 24, (10, 20))
        rang = fi.groupby("code_insee").size().sort_values(ascending=False)
        k_max = len(rang)
        k_com = c[2].slider("Communes prioritaires (les plus touchées)", 1, k_max, k_max)

        communes = set(rang.head(k_com).index)
        sel = (fi["code_insee"].isin(communes) & fi["mois"].between(*mois)
               & (fi["heure"] >= heures[0]) & (fi["heure"] < heures[1]))
        effort = ((mois[1] - mois[0] + 1) / 12) * ((heures[1] - heures[0]) / 24)
        couv = sel.mean()
        k = st.columns(4)
        k[0].metric("Feux couverts", pct(couv), help=f"{int(sel.sum())} feux sur {len(fi)}")
        k[1].metric("Surface brûlée couverte", pct(fi.loc[sel, "surface_parcourue_ha"].sum()
                                                    / fi["surface_parcourue_ha"].sum()))
        k[2].metric("Effort en temps", pct(effort))
        k[3].metric("Rendement (couverture ÷ effort)", nb(couv / effort, 1) if effort else "—")

        scen = []
        for nom_m, (m0, m1) in {"Toute l'année": (1, 12), "Mars-sept.": (3, 9), "Avril-août": (4, 8),
                                "Juin-sept. (MDF)": (6, 9)}.items():
            for nom_h, (h0, h1) in {"24 h/24": (0, 24), "10h-20h": (10, 20), "12h-19h": (12, 19)}.items():
                for kk in [5, 10, k_max]:
                    s = (fi["code_insee"].isin(set(rang.head(kk).index)) & fi["mois"].between(m0, m1)
                         & (fi["heure"] >= h0) & (fi["heure"] < h1))
                    scen.append({"Scénario": f"{'Toutes' if kk == k_max else f'Top {kk}'} · {nom_m} · {nom_h}",
                                 "Communes": "Toutes" if kk == k_max else f"Top {kk}",
                                 "Effort en temps": ((m1 - m0 + 1) / 12) * ((h1 - h0) / 24),
                                 "Feux couverts": s.mean()})
        sc = pd.DataFrame(scen)
        fig = px.scatter(sc, x="Effort en temps", y="Feux couverts", color="Communes", hover_name="Scénario",
                         color_discrete_sequence=[ROUGE, ORANGE, GRIS],
                         title="36 scénarios : plus un point est en haut à gauche, plus il est efficace")
        fig.add_scatter(x=[effort], y=[couv], mode="markers", name="Votre réglage",
                        marker=dict(symbol="star", size=18, color="black"))
        fig.update_layout(height=430, xaxis_tickformat=".0%", yaxis_tickformat=".0%")
        st.plotly_chart(fig, width="stretch")


# ================================================================ 5. RECOMMANDATION ET ROI
elif page == "5. Recommandation et ROI":
    st.title("Recommandation 2027 et ROI prévisionnel")
    st.caption("Seine-et-Marne, référence 2012-2025 (indépendante des filtres de la barre latérale) · "
               "calcul : pipeline/roi.py · dossier : kpi/05_dossier_roi.md")
    st.markdown("""
1. **Dix communes prioritaires** (73 % des feux du 77), en commençant par **Fontainebleau** (51 %) ; les neuf autres servent de témoins en 2027.
2. **Avril à août, 12 h-18 h, mercredis et dimanches** à Fontainebleau : 43 jours, 258 heures-équipe.
3. **Météo des forêts en appui, pas en déclencheur** : au seuil orange, aucun des 30 jours avec feu de 2024-2025 n'était annoncé.
4. **Évaluer** à l'automne 2027 et décider fin 2029, par rapport à la référence 2012-2025 et aux communes témoins.
""")
    expo = roi.exposition(fi_all)
    feux_saison, ha_feu = roi.taux_de_base(expo)
    jours = roi.jours_pilote(roi.HORIZON[0])
    k = st.columns(4)
    k[0].metric("Feux du créneau (2012-2025)", nb(expo["pilote_feux_creneau"].sum()),
                help="Fontainebleau, avril-août, 12 h-18 h, mercredis et dimanches")
    k[1].metric("Feux par saison", nb(feux_saison, 2))
    k[2].metric("Surface brûlée par saison", f"{nb(feux_saison * ha_feu, 2)} ha")
    k[3].metric("Surveillance par saison", f"{jours} j · {jours * 6} h-équipe")

    st.subheader("Hypothèses")
    scen = st.radio("Scénario de départ", list(roi.SCENARIOS), index=1, horizontal=True,
                    help="Prudent : coûts hauts, aucun effet. Optimiste : indemnité SPV officielle, effet de 25 %.")
    p = roi.parametres(scen)
    c = st.columns(5)
    p["effet"] = c[0].slider("Effet sur les feux du créneau (%)", 0, 100, int(100 * p["effet"]), 5,
                             help="Hypothèse critique : non mesurable avant le pilote") / 100
    p["cout_agent_h"] = c[1].number_input("Coût d'un agent (€/h)", 5.0, 80.0, float(round(p["cout_agent_h"], 2)), 1.0,
                                          help="Indemnité SPV 2026 : 10,03 €/h (sous-officier + caporal)")
    p["agents_par_equipe"] = c[2].number_input("Agents par équipe", 1, 6, int(p["agents_par_equipe"]))
    p["cout_vehicule_h"] = c[3].number_input("Véhicule (€/h)", 0.0, 100.0, float(p["cout_vehicule_h"]), 5.0)
    p["cout_intervention"] = c[4].number_input("Intervention évitée (€/feu)", 0.0, 20000.0,
                                               float(p["cout_intervention"]), 100.0)

    ech = roi.echeancier(p, expo, jours)
    cout, benef = ech["cout"].sum(), ech["benefice"].sum()
    retour = ech.loc[ech["cumul_net"] >= 0, "saison"]
    evites = p["effet"] * feux_saison * len(roi.HORIZON)
    k = st.columns(5)
    k[0].metric("Coût sur 3 saisons", f"{nb(cout)} €")
    k[1].metric("Bénéfice sur 3 saisons", f"{nb(benef)} €", help=f"{nb(evites, 2)} feu(x) évité(s) en espérance")
    k[2].metric("ROI", pct((benef - cout) / cout))
    k[3].metric("Délai de retour", str(int(retour.iloc[0])) if len(retour) else "Non atteint")
    k[4].metric("Valeur d'un feu évité nécessaire", f"{nb(cout / evites)} €" if evites else "—",
                help=f"Valeur actuelle : {nb(roi.valeur_feu_evite(p, ha_feu))} € "
                     f"(intervention + {nb(ha_feu, 2)} ha × {nb(roi.VALEUR_HECTARE)} €)")

    g, d = st.columns(2)
    fig = go.Figure()
    fig.add_bar(x=ech["saison"], y=-ech["cout"], name="Coûts", marker_color=GRIS)
    fig.add_bar(x=ech["saison"], y=ech["benefice"], name="Bénéfices", marker_color=ORANGE)
    fig.add_scatter(x=ech["saison"], y=ech["cumul_net"], name="Cumul net", mode="lines+markers",
                    line=dict(color=ROUGE, width=3))
    fig.add_hline(y=0, line_color="black", line_width=1)
    fig.update_layout(title="Échéancier (€)", barmode="relative", height=380, xaxis=dict(dtick=1),
                      legend=dict(orientation="h", y=-0.15))
    g.plotly_chart(fig, width="stretch")

    valeurs = [1_000, 5_000, 10_000, 25_000, 50_000, 75_000, 100_000, 150_000, 200_000, 300_000]
    sens = pd.DataFrame({"Valeur d'un feu évité (€)": valeurs,
                         "ROI": [(p["effet"] * feux_saison * len(roi.HORIZON) * v - cout) / cout for v in valeurs]})
    fig = px.line(sens, x="Valeur d'un feu évité (€)", y="ROI", markers=True, color_discrete_sequence=[ROUGE],
                  title=f"Sensibilité : ROI selon la valeur d'un feu évité (effet {p['effet']:.0%})")
    fig.add_hline(y=0, line_dash="dash", line_color="black")
    fig.add_vline(x=roi.valeur_feu_evite(p, ha_feu), line_dash="dot", line_color=GRIS,
                  annotation_text="valeur retenue", annotation_position="top left")
    fig.update_layout(height=380, yaxis_tickformat=".0%", xaxis_type="log")
    d.plotly_chart(fig, width="stretch")

    st.subheader("Trois scénarios")
    t = roi.scenarios(expo)
    st.dataframe(pd.DataFrame({
        "Scénario": t["scenario"], "Effet": t["effet_pct"].map(lambda v: f"{v:.0f} %"),
        "Coût 3 saisons": t["cout_total_3_saisons"].map(lambda v: f"{nb(v)} €"),
        "Feux évités": t["feux_evites_3_saisons"].map(lambda v: nb(v, 2)),
        "Bénéfice 3 saisons": t["benefice_3_saisons"].map(lambda v: f"{nb(v)} €"),
        "ROI": (t["roi_pct"] / 100).map(pct),
        "Hectares à éviter pour rentabiliser": t["hectares_a_eviter_pour_rentabilite"].map(lambda v: nb(v, 1))}),
        hide_index=True, width="stretch")
    st.caption("Statut des chiffres : feux et surfaces calculés sur data/mart ; indemnité SPV (arrêté du 29/09/2026) "
               "et valeur ONF de l'hectare (8 550 €) sourcées ; autres coûts et effets = hypothèses à remplacer "
               "par les données du SDIS 77. Le ROI est prévisionnel : le pilote n'a pas eu lieu.")


# ================================================================ 6. LIMITES
else:
    st.title("Limites — ce que ces chiffres ne disent pas")
    st.markdown("""
- **Feux recensés** : la BDIFF (export IDF, type F) ne garantit pas l'exhaustivité des départs de feu ni des interventions du SDIS.
- **Q3 repose sur deux saisons (2024-2025)** et 36 feux en Seine-et-Marne ; en 2024 le 77 est resté au niveau 1 tous les jours.
- **36 % des feux du 77 ont lieu hors saison Météo des forêts** (printemps) : l'indice ne peut rien en dire.
- L'indice est **départemental** ; les feux du 77 sont concentrés sur la forêt de Fontainebleau.
- **L'heure de première alerte n'est pas l'heure de départ** du feu.
- Le **MOS** reçu ne contient que les forêts 2025 : pas de mesure de la déforestation.
- Sans **budget, coûts ni effectifs**, Q4 donne des scénarios de couverture, pas une allocation optimale.
- **Corrélation ≠ causalité** ; les recommandations sont à valider par le SDIS 77.

Détails : `docs/specification.md` (section 14) et `docs/journal-des-decisions.md`.
""")

st.sidebar.divider()
st.sidebar.caption("Données : data/mart/ (modèle en étoile) · `python run_pipeline.py` pour les recalculer")
