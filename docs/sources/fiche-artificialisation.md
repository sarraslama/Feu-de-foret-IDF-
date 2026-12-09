# Fiche source — Artificialisation des sols (commune et département)

Fichiers reçus : `data/raw/artif-commune.csv`, `data/raw/artif-departement.csv` · Questions : Q1, Q4 (contexte)

| Rubrique | Valeur |
|---|---|
| Propriétaire et système | Données d'artificialisation des sols (observatoire de l'artificialisation, à partir des fichiers fonciers) — producteur **non vérifié** dans le fichier. |
| Mode d'accès et format | CSV `,` avec guillemets. |
| Grain (une ligne = ?) | Commune (resp. département) × couple de millésimes (`millesimes_1` → `millesimes_2`). |
| Emprise géographique | France entière ; filtre IDF : 1 267 communes, 8 départements (77 : 507 communes). |
| Période réellement couverte | 77 : **2017 → 2021** ; autres départements IDF : **2018 → 2021**. |
| Date de dernière mise à jour affichée | **Non vérifiée**. |
| Fréquence de mise à jour | **Non vérifiée** (millésime annuel supposé). |
| Volumétrie | Commune : 34 931 lignes (national) ; département : 100 lignes. |
| Clés disponibles | `commune_code` (INSEE), `departement_code`, `epci_code`, `scot_code`. |
| Données personnelles | Aucune. |
| Licence | **Non vérifiée**. |
| Questions servies | Q1 (profil des communes touchées), Q4 (contexte territorial) ; sert aussi de **référentiel communal** (RQ7). |

## Points d'attention

- Aucune valeur manquante sur les mesures en IDF (correction de la spec v1, D-016) ; `scot_code` vide pour 613 communes (champ facultatif).
- 176 flux de surface négatifs : conservés (désartificialisation ou correction de cadastre).
- Millésimes différents entre le 77 et le reste de l'IDF : comparer les flux en **points par an** si on compare des départements.
- L'artificialisation décrit le territoire, pas le risque de feu.
