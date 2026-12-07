# Restitution Power BI — pas à pas

Tables à charger : les 6 CSV de `data/mart/` (séparateur `,`, encodage UTF-8, point décimal).
Si Power BI lit les décimales comme du texte (paramètres régionaux français) : *Transformer les données* → colonne → *Modifier le type* → *Utilisation des paramètres régionaux…* → « Anglais (États-Unis) ».

## 1. Types à vérifier dans Power Query

| Table | Colonne | Type |
|---|---|---|
| toutes | `code_insee`, `code_dep`, `numero`, `id_incendie` | **Texte** (sinon les zéros initiaux disparaissent, D-002) |
| `fait_incendies` | `date` | Date ; `date_heure_alerte` : Date/heure |
| `fait_jour_departement`, `dim_temps` | `date` | Date |
| `fait_incendies` | `niveau_mdf_prevu_j1`, `niveau_mdf_prevu_j2` | Nombre entier (vide hors saison MDF) |

## 2. Relations (vue Modèle)

| De (plusieurs) | Vers (un) | Active |
|---|---|---|
| `fait_incendies[code_insee]` | `dim_commune[code_insee]` | oui |
| `dim_commune[code_dep]` | `dim_departement[code_dep]` | oui |
| `fait_incendies[date]` | `dim_temps[date]` | oui |
| `fait_incendies[niveau_mdf_prevu_j1]` | `dim_niveau_mdf[niveau]` | oui |
| `fait_jour_departement[code_dep]` | `dim_departement[code_dep]` | oui |
| `fait_jour_departement[date]` | `dim_temps[date]` | oui |
| `fait_jour_departement[niveau_prevu_j1]` | `dim_niveau_mdf[niveau]` | oui |

Marquer `dim_temps` comme table de dates (colonne `date`). Trier `nom_mois` par `mois` et `jour_semaine` par `jour_semaine_num`.

## 3. Paramètre de seuil (Q3)

*Modélisation* → *Nouveau paramètre* → *Plage numérique* : nom `Seuil`, de 2 à 4, pas de 1, valeur par défaut 3. Power BI crée la table `Seuil` et la mesure `Seuil Valeur`.

## 4. Mesures DAX

```DAX
-- Q1 / Q2 -----------------------------------------------------------------
Nb incendies = COUNTROWS ( fait_incendies )

Surface brûlée (ha) = SUM ( fait_incendies[surface_parcourue_ha] )

Part des incendies (%) =
DIVIDE ( [Nb incendies], CALCULATE ( [Nb incendies], ALLSELECTED ( fait_incendies ) ) )

Incendies pour 1000 ha de forêt =
DIVIDE ( [Nb incendies], SUM ( dim_commune[surface_foret_2025_ha] ) ) * 1000

-- Q3 : matrice de confusion au grain département × jour -------------------
Jours évaluables =
CALCULATE ( COUNTROWS ( fait_jour_departement ), fait_jour_departement[evaluable] = TRUE () )

Jours en alerte =
CALCULATE ( [Jours évaluables], fait_jour_departement[niveau_prevu_j1] >= [Seuil Valeur] )

Faux positifs (jours) =
CALCULATE ( [Jours en alerte], fait_jour_departement[feu_recense] = FALSE () )

Faux négatifs (jours) =
CALCULATE ( [Jours évaluables],
    fait_jour_departement[niveau_prevu_j1] < [Seuil Valeur],
    fait_jour_departement[feu_recense] = TRUE () )

Feux saison MDF =
CALCULATE ( SUM ( fait_jour_departement[nb_incendies] ), fait_jour_departement[evaluable] = TRUE () )

Feux jour sous seuil =
CALCULATE ( [Feux saison MDF], fait_jour_departement[niveau_prevu_j1] < [Seuil Valeur] )

-- Indicateur principal I-Q3a, avec garde-fou de volume (≥ 10 feux)
Taux feux jour sous seuil (%) =
IF ( [Feux saison MDF] < 10, BLANK (), DIVIDE ( [Feux jour sous seuil], [Feux saison MDF] ) )

-- Contrepoids I-Q3b
Part jours alerte sans feu (%) = DIVIDE ( [Faux positifs (jours)], [Jours en alerte] )
```

## 5. Pages proposées

| Page | Question | Visuels |
|---|---|---|
| 1. Où ? | Q1 | Carte (`dim_commune[lat_centre_foret]`, `lon_centre_foret`, taille = Nb incendies) ; barres top 10 communes ; carte KPI « part de Fontainebleau » ; tableau part boisée / artificialisation |
| 2. Quand ? | Q2 | Colonnes par mois ; colonnes par heure ; anneau par tranche horaire ; segment Année ; carte KPI « part hors saison MDF » |
| 3. L'indice MDF | Q3 | Segment `Seuil` ; matrice VP/FP/FN/VN ; cartes KPI I-Q3a et I-Q3b côte à côte ; volume de feux affiché ; colonnes « feux par niveau prévu » |
| 4. Où et quand cibler ? | Q4 | Table `kpi/resultats/q4_scenarios_ciblage_77.csv` : nuage de points effort (x) / part des feux couverts (y) |
| 5. Limites | toutes | Texte : sources, périodes, ce que les chiffres ne disent pas (spécification, section 14) |
