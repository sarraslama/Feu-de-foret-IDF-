# Restitution — tableau de bord Streamlit

Tableau de bord du SDIS 77, construit sur le modèle en étoile (`data/mart/`).

## Lancer

Depuis la racine du dépôt :

```bash
pip install -r restitution/requirements.txt
python run_pipeline.py            # seulement si data/mart/ doit être recalculé
streamlit run restitution/app.py
```

Le navigateur s'ouvre sur http://localhost:8501.

## Pages

| Page | Question | Contenu |
|---|---|---|
| 1. Où ? | Q1 | Indicateurs, top des communes, carte, profil des communes touchées (part boisée, artificialisation) |
| 2. Quand ? | Q2 | Répartition par mois (saison Météo des forêts en couleur), heure, jour, année |
| 3. L'indice Météo des forêts | Q3 | Seuil 2/3/4, horizon J+1/J+2, I1, G1, G2, matrice de confusion, chronologie |
| 4. Où et quand cibler ? | Q4 | Simulation mois × créneau × communes, 36 scénarios effort / couverture |
| 5. Recommandation et ROI | Q4 / O1 | Recommandations 2027, hypothèses de coûts réglables, ROI sur 3 saisons, échéancier, sensibilité (`pipeline/roi.py`) |
| 6. Limites | toutes | Ce que les chiffres ne disent pas |

Filtres communs (barre latérale) : département (77 par défaut, ou toute l'Île-de-France) et années.

Les indicateurs reprennent ceux du jeu KPI collectif (I1, G1, G2) ; les valeurs affichées sont identiques à celles de `kpi/resultats/` (vérifié : 77, seuil 2, J+1 → I1 = 80 %, G1 = 72,7 %, G2 = 9,2 %).
