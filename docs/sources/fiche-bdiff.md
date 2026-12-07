# Fiche source — BDIFF (Base de données sur les incendies de forêts en France)

Fichier reçu : `data/raw/Incendies.csv` · Profil : `docs/qualite/profil-sources.md` · Questions : Q1, Q2, Q3, Q4

| Rubrique | Valeur |
|---|---|
| Propriétaire et système | BDIFF, base nationale des incendies de forêts (bdiff.agriculture.gouv.fr). Gestionnaire exact : **non vérifié** dans le fichier (aucune mention du producteur dans l'export). |
| Mode d'accès et format | Export manuel depuis l'interface de recherche BDIFF ; CSV séparé par `;`, 3 lignes de métadonnées avant l'en-tête. |
| Grain (une ligne = ?) | **Un incendie** recensé (type de feu F), identifié par Année + Numéro (D-008). |
| Emprise géographique | Critère d'export « Région administrative : ILE-DE-FRANCE ». Incendies présents dans 5 départements : 77 (293), 91 (39), 95 (9), 78 (5), 94 (1). Aucun en 75, 92, 93. |
| Période réellement couverte | Du 2006-07-26 au 2025-11-05 (dates de première alerte). Peu de feux avant 2012 (≤ 6 par an). |
| Date de dernière mise à jour affichée | **Non vérifiée** : l'export indique seulement le critère « jusqu'à 2025-12-31 23:59:00 ». |
| Fréquence de mise à jour | **Non vérifiée** dans le fichier (saisie continue par les services, consolidation annuelle supposée — à confirmer). |
| Volumétrie | 347 lignes × 24 colonnes ; 117 communes distinctes. |
| Clés disponibles | `Code INSEE` (commune, 5 car.), `Département` (2 car.), `Date de première alerte` (jour). Clé propre : (`Année`, `Numéro`). |
| Données personnelles | Aucune donnée nominative. Commune + date + heure rendent un événement localisable (voir spécification, section 7). |
| Licence | **Non vérifiée** dans l'export. |
| Questions servies | Q1 (communes, surfaces), Q2 (dates et heures), Q3 (jours avec feu), Q4 (ciblage). |

## Points d'attention

- 2 `Numéro` en double (1422 et 4399) sur des années différentes → clé composite.
- Champs très incomplets : `Type de peuplement` 0 %, `Précision de la donnée` 3,2 %, `Nature` 37,8 %, `Décès ou bâtiments touchés` 30,5 %, nombres de décès/bâtiments 13,8 %.
- 11 lignes marquées « Données partielles ou non valides » et mention d'un « ancien formulaire » : conservées, signalées par `donnee_partielle`.
- Beaucoup de très petites surfaces (1 m²) : à lire comme des départs de feu maîtrisés, pas comme des erreurs.
