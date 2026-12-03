
# ============================================================
# Projet : Étude de marché Amazon
# Étape 04 : Classification des produits par niche
# ============================================================

# Objectifs :
# - Identifier les différentes niches du marché
# - Classifier les produits à partir de leur titre
# - Utiliser des expressions régulières (Regex)
# - Créer des indicateurs binaires de présence par niche
#
# Statut : pipeline principal
# Entrée : df_clean
# Sortie : df_clean enrichi de 9 colonnes de classification


from IPython.display import display


# ============================================================
# 1. DÉFINITION DES NICHES ET DES MOTS-CLÉS ASSOCIÉS
# ============================================================

categories = {
    "defis": r"défi|challenge|duel|battle",
    "quiz": r"quiz|questionnaire",
    "enigmes": r"énigme|enquête|escape game",
    "activites_maison": r"maison|soirée|\bdates?\b",
    "communication": r"question|conversation|discussion",
    "humour": r"drôle|rire|humour",
    "romance": r"romantique|amour|amoureux",
    "intimite": r"coquin|sexy|\bhot\b|intime|sexuel",
    "saisonnier": r"noël|avent|saint.valentin"
}


# ============================================================
# 2. CLASSIFICATION AUTOMATISÉE DES PRODUITS
# ============================================================

# Vérification de la présence de la colonne titre
if "title" not in df_clean.columns:
    raise ValueError("La colonne title est absente.")

# Parcours du dictionnaire des catégories
for categorie, pattern in categories.items():

    # Recherche des mots-clés dans le titre du produit
    df_clean[categorie] = df_clean["title"].str.contains(
        pattern,
        case=False,  # Ignorer les majuscules et minuscules
        na=False,    # Traiter les titres manquants comme False
        regex=True   # Activer les expressions régulières
    ).astype(int)    # Conversion de True/False en 1/0


# ============================================================
# 3. CONTRÔLE DE LA CLASSIFICATION
# ============================================================

print("Nombre de niches :", len(categories))
print("Nombre de produits traités :", len(df_clean))

# Nombre de produits associés à chaque niche
display(df_clean[list(categories.keys())].sum())

display(df_clean)


# ============================================================
# 4. LIMITES DE LA CLASSIFICATION
# ============================================================

# Un produit peut appartenir à plusieurs niches.
# La classification repose uniquement sur les titres.
# Certains produits peuvent ne correspondre à aucune niche.
# Les expressions régulières peuvent générer des faux positifs.
