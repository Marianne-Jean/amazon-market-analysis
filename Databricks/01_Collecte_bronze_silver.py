
# ============================================================
# Projet : Étude de marché Amazon
# Étape 07 : Ingestion des données Bronze et Silver
# ============================================================

# Objectifs :
# - Convertir les DataFrames Pandas en DataFrames Spark
# - Créer une vue temporaire pour les analyses SQL
# - Stocker les données brutes dans la couche Bronze
# - Stocker les données nettoyées dans la couche Silver
# - Utiliser le format Delta Lake
#
# Statut : pipeline principal
# Environnement : Databricks / PySpark
# Entrées : df_raw, df_final
#
# Prérequis : création des schémas Bronze et Silver
#
# Sorties :
# - workspace.bronze.amazon_raw
# - workspace.silver.livres_couple


# ============================================================
# 1. CONVERSION DU DATAFRAME PANDAS EN SPARK
# ============================================================

df_spark = spark.createDataFrame(df_final)

# Création d'une vue temporaire accessible en SQL
df_spark.createOrReplaceTempView("livres_couple")


# ============================================================
# 2. CRÉATION DE LA TABLE BRONZE
# ============================================================

# Conversion des données brutes en JSON
# Chaque enregistrement est conservé dans une ligne

df_bronze = spark.createDataFrame(
    df_raw.to_json(
        orient="records",
        lines=True
    ).splitlines(),
    "string"
).toDF("raw_json")

# Stockage des données brutes au format Delta

df_bronze.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.bronze.amazon_raw")

print("Table Bronze créée avec succès.")


# ============================================================
# 3. CRÉATION DE LA TABLE SILVER
# ============================================================

# Stockage des données nettoyées, classifiées et filtrées

df_spark.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.silver.livres_couple")

print("Table Silver créée avec succès.")


# ============================================================
# 4. CONTRÔLE DE LA VOLUMÉTRIE
# ============================================================

print("Nombre de lignes Bronze :", df_bronze.count())
print("Nombre de lignes Silver :", df_spark.count())


# ============================================================
# 5. LIMITES ET PRÉCAUTIONS
# ============================================================

# Le mode overwrite remplace les données existantes.
# Il est adapté à notre étude ponctuelle du marché.
#
# Pour une collecte récurrente, une stratégie
# d'historisation des données serait préférable.
#
# La session Spark est fournie par Databricks.
# Les DataFrames df_raw et df_final doivent être disponibles.
