
# ============================================================
# Projet : Étude de marché Amazon
# Étape 06 : Filtrage et pertinence des produits
# ============================================================

# Objectifs :
# - Vérifier la pertinence des produits collectés
# - Exclure les produits hors périmètre
# - Contrôler la volumétrie après filtrage
# - Préparer les données destinées à la couche Silver
#
# Statut : pipeline principal
# Entrée : df_clean
# Sortie : df_final


from IPython.display import display


# ============================================================
# 1. IDENTIFICATION DES PRODUITS PERTINENTS
# ============================================================

# Recherche de mots-clés associés à l'univers du couple
df_clean["pertinent_couple"] = (
    df_clean["title"].str.contains(
        r"couple|amoureux|amoureuse|partenaire|conjoint",
        case=False,
        na=False,
        regex=True
    )
)


# ============================================================
# 2. FILTRAGE DES PRODUITS
# ============================================================

# Conservation des produits correspondant aux critères
df_final = df_clean[
    df_clean["pertinent_couple"]
].copy()


# ============================================================
# 3. CONTRÔLE DE LA VOLUMÉTRIE
# ============================================================

nombre_initial = len(df_clean)
nombre_final = len(df_final)
nombre_exclus = nombre_initial - nombre_final

print("Avant filtrage :", nombre_initial)
print("Après filtrage :", nombre_final)
print("Produits exclus :", nombre_exclus)

# Calcul du taux de pertinence
if nombre_initial > 0:
    taux_pertinence = nombre_final / nombre_initial * 100
    print("Taux de pertinence :", round(taux_pertinence, 2), "%")

display(df_final)


# ============================================================
# 4. LIMITES DE LA MÉTHODE
# ============================================================

# Le filtrage repose uniquement sur les titres des produits.
# Certains produits pertinents peuvent être exclus.
# Certains produits hors périmètre peuvent être conservés.
# Une validation manuelle permettrait d'affiner les résultats.
