# Présentation — Projet "La poule qui chante"
## Expansion internationale à l'exportation de volaille

> **Objectif** : Identifier les pays les plus attractifs pour exporter du poulet français, à partir d'une analyse data (FAO + Banque Mondiale) couplée à une segmentation par ACP et clustering.

---

## 1. Contexte et enjeux

- Entreprise française fictive "La poule qui chante" qui souhaite se développer à l'international.
- Marché mondial de la volaille : forte concurrence, enjeux sanitaires, logistiques et géopolitiques.
- **Question métier** : quels pays offrent le meilleur compromis entre demande importable, pouvoir d'achat, stabilité et accessibilité ?

**Note présentateur** : insister sur le fait qu'on ne cherche pas le "plus gros marché", mais le marché le plus **propice à l'entrée** d'un exportateur.

---

## 2. Données mobilisées

| Source | Indicateurs | Utilité |
|---|---|---|
| **FAO** | Disponibilité alimentaire, production, importations, population | Données de base sur la consommation et les échanges de volaille |
| **Banque Mondiale (WDI / WGI)** | PIB/habitant, stabilité politique, taux d'urbanisation, sous-nutrition | Dimensions économique, institutionnelle et sociale (PESTEL) |

- Année de référence : **2017**.
- Niveau géographique : pays du monde, appariés via codes **ISO3**.
- Variables finales retenues : population, consommation de volaille, imports/production par habitant, TDI, PIB/hab, stabilité politique, urbanisation, affordability.

**Note présentateur** : préciser qu'on a exclu la France (pays d'origine) et les micro-États (pop < 1M, imports < 5 kt).

---

## 3. Méthodologie en 4 étapes

### 3.1. Préparation et nettoyage

- Harmonisation des noms de pays (accents, correspondance ISO3).
- Calcul de ratios métier :
  - Consommation de volaille (kg/hab).
  - Production et importations de volaille (kg/hab).
  - **Taux de dépendance aux importations (TDI)** = imports / dispo intérieure.
  - Croissance démographique (CAGR 2000-2017 et 2013-2017).
- Filtres métier : pop ≥ 1M habitants et imports ≥ 5 kt.
- Résultat : **96 pays** retenus, couvrant ~52 % de la population mondiale.

**Note présentateur** : le TDI est clé — un pays qui importe déjà beaucoup de volaille a un canal logistique et réglementaire ouvert.

### 3.2. Analyse exploratoire (EDA)

- Statistiques descriptives et détection des outliers (Chine, USA, pays du Golfe...).
- **Boîtes à moustaches** :
  - Variables positives en échelle log (population, PIB, imports...).
  - Variables signées standardisées (stabilité politique, croissance...).
- **Histogrammes** des variables clés (log quand nécessaire).
- **Matrice de corrélations** pour identifier les redondances.

**Note présentateur** : les variables de taille (population, imports en volume) sont très skewées — d'où l'importance de standardiser avant l'ACP.

### 3.3. Analyse en Composantes Principales (ACP)

- Objectif : réduire la dimension et éliminer la collinéarité.
- Standardisation des 13 variables.
- Résultat : les **3 premières composantes** capturent l'essentiel de l'information.
- **Cercle des corrélations** pour interpréter les axes :
  - **F1** : dimension de développement économique (PIB/hab, urbanisation, affordability, stabilité).
  - **F2** : dimension de dépendance commerciale (TDI, imports par habitant).
- **Plan factoriel** des pays pour repérer les individus atypiques.

**Note présentateur** : montrer le cercle F1 x F2 et expliquer que les pays en haut à droite sont riches ET dépendants des importations.

### 3.4. Clustering

- **CAH** (Ward) et **K-Means** sur les 3 premières composantes ACP.
- Choix de **K = 4** clusters (méthode du coude + silhouette).
- Profilage des clusters via heatmap standardisée.
- Le **cluster cible** est identifié automatiquement comme celui qui combine :
  - les importations moyennes les plus élevées,
  - un PIB/hab élevé.

**Note présentateur** : l'ultime version améliore l'original en clusterisant sur les axes ACP plutôt que sur les variables brutes (moins de bruit).

---

## 4. Score d'attractivité global (PESTEL enrichi)

Le score n'est pas limité au seul cluster cible. Il est calculé sur l'ensemble des pays **éligibles** après application de seuils PESTEL minimaux :

- Imports de volaille ≥ 20 kt
- Consommation de volaille ≥ 3 kg/hab
- PIB/hab ≥ 1 500 USD
- Stabilité politique ≥ -1,5

Cela donne **~64 pays éligibles**, suffisamment pour construire un Top 15 varié et actionnable.

### Critères et pondérations du score

| Critère | Poids | Dimension PESTEL |
|---|---|---|
| Importations de volaille (volume) | 15 % | Économique / Marché |
| Importations de volaille (kg/hab) | 10 % | Économique / Ouverture commerciale |
| Consommation par habitant | 15 % | Social / Appétence |
| TDI (dépendance aux imports) | 15 % | Économique / Dépendance commerciale |
| PIB/habitant | 15 % | Économique / Pouvoir d'achat |
| Stabilité politique | 10 % | Politique / Risque pays |
| Croissance démographique | 5 % | Démographique / Dynamique future |
| Taux d'urbanisation | 5 % | Social / Modernité des circuits |
| Accessibilité financière (Affordability) | 10 % | Social / Capacité d'achat |

**Note présentateur** : le clustering sert à **comprendre la structure** des pays ; le score PESTEL sert à **classer** les pays éligibles de manière transparente.

---

## 5. Résultats et recommandations

### Top des pays cibles identifiés

Le **Top 15** est visualisé sous forme de barres horizontales avec :
- le score global,
- le cluster d'appartenance,
- les imports, la consommation, le PIB/hab, la stabilité et l'urbanisation en info-bulle.

Le Top 15 obtenu (par ordre de score global décroissant) :
1. Chine — RAS de Hong-Kong (0,895)
2. Émirats arabes unis (0,653)
3. Pays-Bas (0,560)
4. Koweït (0,539)
5. Arabie saoudite (0,538)
6. Japon (0,537)
7. Royaume-Uni (0,506)
8. Allemagne (0,497)
9. Belgique (0,493)
10. Danemark (0,486)
11. Irlande (0,484)
12. États-Unis (0,480)
13. Canada (0,457)
14. Suisse (0,455)
15. Oman (0,445)

**Note présentateur** : le classement mélange désormais des marchés matures à fort pouvoir d'achat (Europe, Japon, Amérique du Nord) et des marchés du Golfe très dépendants des importations. C'est plus équilibré qu'un classement limité à un seul cluster.

### Recommandations opérationnelles

1. **Prioriser les pays du Top 15** (score global > 0,40) tout en distinguant les stratégies par région.
2. **Vérifier les barrières non tarifaires** (normes sanitaires, circuits de distribution, concurrence locale).
3. **Segmenter l'approche** :
   - Pays du Golfe : premium / circuits modernes.
   - Marchés asiatiques : volumes, logistique portuaire.
4. **Ré-actualiser l'analyse** avec des données plus récentes (post-COVID, inflation, conflits).

---

## 6. Limites et perspectives

### Limites

- Données **2017** : certaines dynamiques récentes (Ukraine, inflation, COVID) ne sont pas capturées.
- Le score reste **arbitraire** dans ses pondérations.
- Pas de données sur la **concurrence locale** ni sur les **barrières réglementaires**.
- Hong-Kong est une RAS chinoise : contexte commercial et politique spécifique à creuser.

### Perspectives

- Intégrer des données de **distance / coût de transport** (portuaire, aérien).
- Ajouter un indicateur de **facilité à faire des affaires** (Doing Business).
- Scénariser les pondérations du score (stratégie volume vs. stratégie premium).
- Réaliser une **analyse temporelle** sur plusieurs années pour repérer les tendances.

---

## 7. Structure de la présentation orale suggérée

| Durée | Section |
|---|---|
| 2 min | Contexte et problématique |
| 3 min | Données et filtrage métier |
| 5 min | Méthodologie (EDA, ACP, clustering) |
| 4 min | Score d'attractivité et résultats |
| 3 min | Recommandations et limites |
| 2 min | Questions |

---

## 8. Fichiers produits

- `Thouvenin_Thomas_01_preparation_nettoyage_analyse_exploratoire_072026.ipynb` : préparation, nettoyage et analyse exploratoire (nécessite les fichiers sources FAO `DisponibiliteAlimentaire_2017.csv` et `Population_2000_2018.csv` pour être ré-exécuté).
- `Thouvenin_Thomas_02_acp_clustering_visualisations_072026.ipynb` : ACP, clustering, score d'attractivité et recommandations (reproduit à l'identique les trois CSV ci-dessous à partir de `donnees_volaille_nettoyees.csv`).
- `donnees_volaille_nettoyees.csv` : dataset nettoyé des 96 pays retenus (15 variables).
- `resultats_clustering_ultime.csv` : dataset avec labels de clusters (K-Means et CAH).
- `scores_attractivite_ultime.csv` : sous-scores et score global des 64 pays éligibles PESTEL.
- `carte_ultime.csv` : Top 20 des pays cibles (séparateur point-virgule).
- `Thouvenin_Thomas_03_presentation_072026.pptx` : support de présentation (17 slides).

---

> **Message clé** : La combinaison d'une analyse factorielle et d'un clustering permet de passer d'un classement "grossier" des pays à une **segmentation stratégique** appuyée sur des critères économiques, démographiques et institutionnels.
