# 📊 Analyseur de Données CSV

Cette application Streamlit permet d'effectuer une analyse exploratoire rapide (EDA) de fichiers CSV. Elle offre une vue d'ensemble immédiate sur la structure, la qualité et les relations entre les données.

## 🚀 Fonctionnalités

* **Vue d'ensemble :** Affichage automatique du nombre de lignes, de colonnes et détection des doublons.
* **Qualité des données :** Inspection du type de données par colonne et identification des valeurs manquantes.
* **Statistiques :** Calcul des mesures descriptives (moyenne, écart-type, quartiles, etc.).
* **Visualisations interactives :**
    * **Histogrammes :** Visualisation de la distribution des variables numériques.
    * **Nuages de points (Scatter Plots) :** Analyse de la corrélation entre deux variables numériques.

## 🛠 Prérequis

Assurez-vous d'avoir Python installé sur votre machine. Les bibliothèques suivantes sont requises :

* `streamlit`
* `pandas`
* `plotly`

Vous pouvez les installer via pip :

```bash
pip install streamlit pandas plotly