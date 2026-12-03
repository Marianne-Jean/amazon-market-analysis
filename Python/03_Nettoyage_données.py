
# ============================================================
# Projet : Étude de marché Amazon
# Étape 03 : Nettoyage et contrôle qualité des données
# ============================================================

# Objectifs :
# - Supprimer les doublons
# - Sélectionner les colonnes pertinentes
# - Contrôler la qualité des données
# - Identifier les valeurs manquantes
# - Supprimer les colonnes non retenues
# - Harmoniser les noms des colonnes
#
# Statut : pipeline principal
# Entrée : df_raw
# Sortie : df_clean


import pandas as pd
from IPython.display import display


# ============================================================
# 1. DÉDUPLICATION DES PRODUITS
# ============================================================

# Identification des produits uniques à partir de leur ASIN
df_products = df_raw.drop_duplicates(
    subset=["asin"]
).copy()

# Identification des produits uniques par mot-clé
df_searches = df_raw.drop_duplicates(
    subset=["asin", "keyword"]
).copy()

print("Produits distincts :", len(df_products))
print("Produits par recherche :", len(df_searches))

display(df_products)


# ============================================================
# 2. SÉLECTION DES COLONNES PERTINENTES
# ============================================================

colonnes = [
    "position",
    "asin",
    "title",
    "link_clean",
    "thumbnail",
    "rating",
    "reviews",
    "extracted_price",
    "sponsored",
    "badges",
    "bought_last_month",
    "extracted_old_price",
    "stock"
]

# Création d'une copie du DataFrame pour le nettoyage
df_clean = df_products.reindex(columns=colonnes).copy()

display(df_clean)


# ============================================================
# 3. CONTRÔLE QUALITÉ DES DONNÉES
# ============================================================

# Analyse des types et de la complétude des données
qualite = pd.DataFrame({
    "type": df_clean.dtypes.astype(str),

    "valeurs_manquantes": df_clean.isna().sum(),

    "pourcentage_manquant": (
        df_clean.isna().mean() * 100
    ).round(2)
})

# Présentation du rapport de qualité
display(
    qualite.reset_index()
    .rename(columns={"index": "colonne"})
)


# ============================================================
# 4. SUPPRESSION DES COLONNES NON RETENUES
# ============================================================

df_clean = df_clean.drop(
    columns=["extracted_old_price", "stock"]
)


# ============================================================
# 5. HARMONISATION DES NOMS DE COLONNES
# ============================================================

df_clean = df_clean.rename(columns={
    "extracted_price": "price_eur",
    "rating": "average_rating",
    "reviews": "review_count"
})


# ============================================================
# 6. CONTRÔLE FINAL DU NETTOYAGE
# ============================================================

print("Nombre de lignes après nettoyage :", len(df_clean))
print("Nombre de colonnes :", len(df_clean.columns))
print("Nombre de doublons ASIN :", df_clean["asin"].duplicated().sum())

display(df_clean)
