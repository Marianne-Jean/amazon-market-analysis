
# ============================================================
# Projet : Étude de marché Amazon
# Étape 05 : Exploration et analyse statistique des données
# ============================================================

# Objectifs :
# - Étudier la répartition des produits par niche
# - Calculer les indicateurs statistiques par niche
# - Identifier les premières opportunités du marché
# - Réaliser une première analyse concurrentielle
#
# Statut : phase exploratoire
# Entrées : df_clean, categories
# Sorties : analyse_niches, df_analyse, df_concurrents
#
# Ce script n'alimente pas directement les tables finales.


import pandas as pd
from IPython.display import display


# ============================================================
# 1. ANALYSE DE LA RÉPARTITION DES PRODUITS PAR NICHE
# ============================================================

# Comptage des produits associés à chaque niche
analyse_niches = (
    df_clean[list(categories.keys())]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Harmonisation des noms de colonnes
analyse_niches.columns = [
    "niche", "nombre_produits"
]

display(analyse_niches)


# ============================================================
# 2. ANALYSE STATISTIQUE DES NICHES
# ============================================================

# Liste destinée à stocker les indicateurs calculés
resultats = []

# Parcours des différentes niches
for categorie in categories:

    # Sélection des produits appartenant à la niche
    produits = df_clean[df_clean[categorie] == 1]

    # Calcul des indicateurs statistiques
    resultats.append({
        "niche": categorie,
        "nombre_produits": len(produits),
        "prix_moyen": produits["price_eur"].mean(),
        "prix_median": produits["price_eur"].median(),
        "note_moyenne": produits["average_rating"].mean(),
        "total_evaluations": produits["review_count"].sum(min_count=1),
        "mediane_evaluations": produits["review_count"].median(),
        "produits_avec_avis": produits["review_count"].count()
    })

# Transformation des résultats en DataFrame
# Arrondi des valeurs numériques à deux décimales
df_analyse = pd.DataFrame(resultats).round(2)

display(df_analyse)


# ============================================================
# 3. PREMIÈRE ANALYSE CONCURRENTIELLE
# ============================================================

# Sélection de la niche "activités à la maison"
# Classement décroissant selon le nombre d'évaluations
df_concurrents = df_clean[
    df_clean["activites_maison"] == 1
].sort_values(
    "review_count", ascending=False
)

# Affichage des 20 produits les plus évalués
display(df_concurrents[[
    "title",
    "price_eur",
    "average_rating",
    "review_count",
    "link_clean"
]].head(20))


# ============================================================
# 4. LIMITES DE L'ANALYSE EXPLORATOIRE
# ============================================================

# Un produit peut appartenir à plusieurs niches.
# Le nombre d'évaluations est un indicateur indirect
# de popularité et ne représente pas le nombre de ventes.
#
# Les analyses sont réalisées avant le filtrage de pertinence.
# Les résultats définitifs seront calculés en SQL
# à partir de la couche Silver.
