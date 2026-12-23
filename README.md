# La poule qui chante — Étude de marché à l'exportation de volaille (OpenClassrooms P4)

[![CI](https://github.com/Mrsaltyx/etude-marche-p4/actions/workflows/ci.yml/badge.svg)](https://github.com/Mrsaltyx/etude-marche-p4/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> **Problème métier** : une entreprise française fictive de volaille (« La poule qui chante ») veut se développer à l'international. Quels pays offrent le meilleur compromis demande importable / pouvoir d'achat / stabilité / accessibilité pour exporter du poulet français ?
>
> **Méthode** : analyse de données publiques FAO + Banque Mondiale (année de référence 2017), Analyse en Composantes Principales (ACP), puis segmentation des pays par clustering (CAH + K-means) et scoring d'attractivité.

## Livrables

| Livrable | Emplacement |
|---|---|
| Notebook 1 — préparation, nettoyage, analyse exploratoire | `notebooks/Thouvenin_Thomas_01_preparation_nettoyage_analyse_exploratoire_072026.ipynb` |
| Notebook 2 — ACP, clustering, visualisations, recommandations | `notebooks/Thouvenin_Thomas_02_acp_clustering_visualisations_072026.ipynb` |
| Présentation de soutenance (PowerPoint) | `docs/presentation_poule_qui_chante.pptx` |
| Brief du projet OpenClassrooms | `docs/brief_openclassrooms.pdf` |
| Notes de présentation / plan des slides | `docs/presentation.md`, `docs/bloc_notes_presentation.md` |
| Résultats exportés (Top 20 cibles, scores, clusters) | `data/carte_ultime.csv`, `data/scores_attractivite_ultime.csv`, `data/resultats_clustering_ultime.csv` |

## Résultats clés

- **96 pays retenus** après filtres métier (population ≥ 1 M, imports de volaille ≥ 5 kt), couvrant ~52 % de la population mondiale (agrégat calculé dans le notebook 1 à partir de `Population_2000_2018.csv`).
- ACP sur variables standardisées (population, consommation, imports/production par habitant, **taux de dépendance aux importations**, PIB/hab, stabilité politique, urbanisation, sous-nutrition).
- Clustering (CAH sur les 3 premières composantes + K-means, k choisi par coude/silhouette) puis **score d'attractivité global pondéré** → Top 20 des pays cibles.

## Données

Les notebooks lisent les CSV par chemin relatif dans le répertoire courant. Pour les exécuter, placez-vous à la racine du dépôt et copiez les fichiers de `data/` à la racine (ou adaptez les chemins) :

```bash
# Git Bash / Linux / macOS :
cp data/*.csv .

# Windows PowerShell (équivalent) :
Copy-Item data\*.csv .

jupyter notebook notebooks/
```

| Fichier | Statut | Source |
|---|---|---|
| `Population_2000_2018.csv` | inclus (`data/`) | FAOSTAT — Population annuelle (domaine OA) |
| `gdp_pc_2017_raw.csv`, `political_stability_2017_raw.csv`, `urbanisation_2017_raw.csv`, `undernourishment_2017_raw.csv` | inclus (`data/`) | Banque Mondiale (WDI/WGI) — régénérables via l'API (le notebook 1 les télécharge automatiquement, fallback local sinon) |
| `donnees_volaille_nettoyees.csv` | inclus (`data/`) | sortie du notebook 1 (entrée du notebook 2) |
| **`DisponibiliteAlimentaire_2017.csv` (~33 Mo)** | **non versionné** (trop volumineux) | **FAOSTAT — Disponibilité alimentaire / Food Balances 2017** : téléchargement public sur <https://www.fao.org/faostat/fr/#data/FBS> (ancien domaine *Food Balance Sheets*), à placer à la racine du répertoire de travail |

## Stack

Python · pandas · NumPy · scikit-learn (ACP, CAH, K-means) · SciPy · Plotly · API Banque Mondiale (`wbdata`/`requests`) · python-pptx (génération des slides via `scripts/make_slides.py`).

---

## English summary

**Business problem**: a (fictional) French poultry company wants to expand internationally — which countries offer the best trade-off between importable demand, purchasing power, political stability and market accessibility for exporting French chicken?

**Approach**: public data from FAOSTAT (food availability, poultry production/imports, population, 2017 reference year) and the World Bank (GDP per capita, political stability, urbanization, undernourishment), cleaned and harmonized via ISO3 country codes. Business ratios (poultry consumption per capita, import dependency rate, demographic growth), business filters (96 countries kept), then **PCA** on standardized variables, **hierarchical + K-means clustering**, and a weighted **attractiveness score** producing a Top 20 of target export markets.

**Deliverables**: two Jupyter notebooks (`notebooks/`), a defense slide deck (`docs/`), and exported results (`data/carte_ultime.csv` — Top 20 targets). The large FAO CSV (~33 MB) is not versioned; download it from FAOSTAT Food Balances (link above). Notebooks expect CSV files in the working directory (copy them from `data/` to the repo root before running).
