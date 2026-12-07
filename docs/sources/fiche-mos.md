# Fiche source — MOS Île-de-France (Mode d'occupation du sol, 79 postes)

Fichier reçu : `data/raw/mos-occupation-du-sol-2025-and-2021-en-79-postes-de-la-region-ile-de-france.csv` (hors Git, D-013) · Questions : Q1, Q4

| Rubrique | Valeur |
|---|---|
| Propriétaire et système | MOS de l'Institut Paris Region (nom du fichier) ; producteur exact et page de téléchargement : **non vérifiés** dans le fichier. |
| Mode d'accès et format | CSV `;`, encodage UTF-8 avec BOM, géométries GeoJSON dans `Geo Shape`. |
| Grain (une ligne = ?) | **Un polygone** d'occupation du sol. Plusieurs polygones par commune. |
| Emprise géographique | 8 départements IDF, 1 204 codes INSEE ; 77 : 20 237 polygones. |
| Période réellement couverte | Millésimes 2021 et 2025. **L'extrait ne contient que les polygones « Bois ou forêts » en 2025** (`mos2025 = 1` sur 100 % des lignes) ; `mos2021` donne leur classe en 2021 (D-009). |
| Date de dernière mise à jour affichée | **Non vérifiée**. |
| Fréquence de mise à jour | Nouveau millésime tous les 4 ans environ (2021 → 2025) — **à vérifier**. |
| Volumétrie | 42 115 lignes, ~66 Mo. |
| Clés disponibles | `insee` (commune). Coordonnées : `Geo Point`, `Geo Shape`. |
| Données personnelles | Aucune. |
| Licence | **Non vérifiée**. |
| Questions servies | Q1 (part boisée des communes touchées), Q4 (exposition des communes). |

## Points d'attention

- 305 géométries vides (0,72 %) : utilisables sans carte (RQ5).
- `st_area_sh` en m², converti en ha.
- Les forêts perdues entre 2021 et 2025 ne sont pas dans l'extrait.
- 77 : 126 838 ha de bois ou forêts en 2025 (somme des polygones).
