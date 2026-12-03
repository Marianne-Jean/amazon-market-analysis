# Databricks notebook source
1. ## Exploration de Google books API
import requests #biblio pr envoyer des requêtes HTTP
import pandas as pd #biblio pr manip des données
url= "https://www.googleapis.com/books/v1/volumes"
params = {
    "q": "jeux pour couple",
    "maxResults": 40,
    "langRestrict": "fr"
}

response = requests.get(url, params=params)

print(response.status_code)

# COMMAND ----------

print(response.text)
# 2. Test de collecte via SerpAPI
# COMMAND ----------

import requests
import pandas as pd
from getpass import getpass # Fonction qui permet de demander une info confidentielle en cachant les caractères choisi

api_key = getpass("Clé API SerpApi : ")

url = "https://serpapi.com/search.json"

params = {
    "engine": "amazon",
    "amazon_domain": "amazon.fr",
    "k": "livre de jeux pour couple",
    "page": 1,
    "api_key": api_key
}

response = requests.get(url, params=params, timeout=60)

print(response.status_code)
# 2.1. Transformation de JSON en tableau
# COMMAND ----------

data = response.json()

df = pd.json_normalize(data.get("organic_results", []))

print("Nombre de produits récupérés :", len(df))

display(df) ## Affichage du tableau dans Databricks

# COMMAND ----------

df.columns.tolist() ## Récupération des noms des colonnes et les convertir en liste python


# COMMAND ----------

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
# 2.2. sélection des colonnes que à garder et création d'une copie pour y travailler
df_books = df[colonnes].copy()

display(df_books)
# 2.3. Rajout de colonnes qui permet de contextualiser les données, donc une meilleur traçabilité
# COMMAND ----------

from datetime import date

df_books["keyword"] = "livre de jeux pour couple"
df_books["platform"] = "Amazon"
df_books["marketplace"] = "FR"
df_books["currency"] = "EUR"
df_books["collection_date"] = date.today()
df_books["search_page"] = 1

display(df_books)
# 2.4. vérifier les valeurs
# COMMAND ----------

display(df_books.isna().sum().reset_index(
    name="missing_values"
)) =========================================================================================================================================================================
# 3. Collecte automatisée des données Amazon
# COMMAND ----------


import time

keywords = [
    "livre de jeux pour couple",
    "livre de défis pour couple",
    "livre quiz pour couple",
    "livre énigmes pour couple",
    "livre jeux drôles pour couple",
    "livre activités couple à la maison",
    "livre questions pour couple",
    "livre jeux romantiques pour couple"
]

all_results = []

for keyword in keywords:
    for page in range(1, 3):

        params = {
            "engine": "amazon",
            "amazon_domain": "amazon.fr",
            "k": keyword,
            "page": page,
            "api_key": api_key
        }

        response = requests.get(
            url, params=params, timeout=60
        )

        if response.status_code == 200:
            data = response.json()

            if "error" in data:
                print(keyword, page, data["error"])
                continue

            temp = pd.json_normalize(
                data.get("organic_results", [])
            )

            temp["keyword"] = keyword
            temp["search_page"] = page
            temp["platform"] = "Amazon"
            temp["marketplace"] = "FR"
            temp["currency"] = "EUR"
            temp["collection_date"] = date.today()

            all_results.append(temp)

            print(keyword, "| Page", page,
                  "| Résultats :", len(temp))

        else:
            print(keyword, page,
                  "| Erreur :", response.status_code)

        time.sleep(1)


# COMMAND ----------

df_raw = pd.concat(all_results, ignore_index=True)

print("Nombre total de lignes :", len(df_raw))
print("Nombre de livres distincts :", df_raw["asin"].nunique())

display(df_raw)
4. ## Duplication des produits
# COMMAND ----------

df_products = df_raw.drop_duplicates(
    subset=["asin"]
).copy()

df_searches = df_raw.drop_duplicates(
    subset=["asin", "keyword"]
).copy()

print("Produits distincts :", len(df_products))
print("Produits par recherche :", len(df_searches))

display(df_products)
5. ## Nettoyage et contrôle qualité
# COMMAND ----------

df_clean = df_products[colonnes].copy()

display(df_clean)

# COMMAND ----------

qualite = pd.DataFrame({
    "type": df_clean.dtypes.astype(str),
    "valeurs_manquantes": df_clean.isna().sum(),
    "pourcentage_manquant": (
        df_clean.isna().mean() * 100
    ).round(2)
})

display(qualite.reset_index())

# COMMAND ----------

df_clean = df_clean.drop(
    columns=["extracted_old_price", "stock"]
)

df_clean = df_clean.rename(columns={
    "extracted_price": "price_eur",
    "rating": "average_rating",
    "reviews": "review_count"
})

display(df_clean)
6. ## Classification des produits par niches
# COMMAND ----------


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

for categorie, pattern in categories.items():

    df_clean[categorie] = df_clean["title"].str.contains(
        pattern,
        case=False,
        na=False,
        regex=True
    ).astype(int)

display(df_clean)
7. ## Analyse statistique des niches

# COMMAND ----------

analyse_niches = (
    df_clean[list(categories.keys())]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

analyse_niches.columns = [
    "niche", "nombre_produits"
]

display(analyse_niches)

# COMMAND ----------


resultats = []

for categorie in categories:

    produits = df_clean[df_clean[categorie] == 1]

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

df_analyse = pd.DataFrame(resultats).round(2)

display(df_analyse)

8. ## Première analyse concurrentielle
# COMMAND ----------

df_concurrents = df_clean[
    df_clean["activites_maison"] == 1
].sort_values(
    "review_count", ascending=False
)

display(df_concurrents[[
    "title",
    "price_eur",
    "average_rating",
    "review_count",
    "link_clean"
]].head(20))
9. ## Filtrage des produits pertinents
# COMMAND ----------

df_clean["pertinent_couple"] = (
    df_clean["title"].str.contains(
        r"couple|amoureux|amoureuse|partenaire|conjoint",
        case=False,
        na=False
    )
)

df_final = df_clean[
    df_clean["pertinent_couple"]
].copy()

print("Avant filtrage :", len(df_clean))
print("Après filtrage :", len(df_final))
print("Produits exclus :", len(df_clean) - len(df_final))

display(df_final)
10. Conversion et création d'une vue temporaire
# COMMAND ----------

df_spark = spark.createDataFrame(df_final)

df_spark.createOrReplaceTempView("livres_couple")

11. Exploration et calcul des KPI
# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT *
# MAGIC FROM livres_couple
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC     COUNT(*) AS nombre_produits,
# MAGIC     ROUND(AVG(price_eur), 2) AS prix_moyen,
# MAGIC     MIN(price_eur) AS prix_minimum,
# MAGIC     MAX(price_eur) AS prix_maximum,
# MAGIC     ROUND(AVG(average_rating), 2) AS note_moyenne,
# MAGIC     SUM(review_count) AS total_evaluations
# MAGIC FROM livres_couple;

# COMMAND ----------

# MAGIC %sql
# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC     current_catalog(),
# MAGIC     current_schema();
12. ## Documentation
# COMMAND ----------

# MAGIC %md
# MAGIC "CREATE	Créer un objet
# MAGIC SCHEMA	Espace permettant d'organiser les tables
# MAGIC IF NOT EXISTS	Créer uniquement si l'objet n'existe pas déjà
# MAGIC workspace.bronze	Nom du catalogue suivi du nom du schéma
13. ## Création et vérification des schémas
# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.bronze;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.silver;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.gold;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SHOW SCHEMAS IN workspace;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.bronze;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.silver;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW SCHEMAS IN workspace;
14. ## Création de la table Bronze
# COMMAND ----------

df_bronze = spark.createDataFrame(
    df_raw.to_json(orient="records", lines=True).splitlines(),
    "string"
).toDF("raw_json")

df_bronze.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.bronze.amazon_raw")
15. ## Création de la table Silver
# COMMAND ----------

df_spark.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.silver.livres_couple")
16. ## Contrôle de volumétrie
# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT 'Bronze' AS couche, COUNT(*) AS nombre_lignes
# MAGIC FROM workspace.bronze.amazon_raw
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'Silver' AS couche, COUNT(*) AS nombre_lignes
# MAGIC FROM workspace.silver.livres_couple;
17. ## Création et consultation des KPI Gold
# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.gold.kpi_marche
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC SELECT
# MAGIC     COUNT(*) AS nombre_produits,
# MAGIC     ROUND(AVG(price_eur), 2) AS prix_moyen,
# MAGIC     MIN(price_eur) AS prix_minimum,
# MAGIC     MAX(price_eur) AS prix_maximum,
# MAGIC     ROUND(AVG(average_rating), 2) AS note_moyenne,
# MAGIC     SUM(review_count) AS total_evaluations
# MAGIC FROM workspace.silver.livres_couple;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT *
# MAGIC FROM workspace.gold.kpi_marche;
18. ## Analyse des niches Gold
# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.gold.analyse_niches
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC SELECT
# MAGIC     niche,
# MAGIC     COUNT(DISTINCT asin) AS nombre_produits,
# MAGIC     ROUND(AVG(price_eur), 2) AS prix_moyen,
# MAGIC     ROUND(MEDIAN(price_eur), 2) AS prix_median,
# MAGIC     ROUND(AVG(average_rating), 2) AS note_moyenne,
# MAGIC     SUM(review_count) AS total_evaluations,
# MAGIC     MEDIAN(review_count) AS mediane_evaluations,
# MAGIC     COUNT(review_count) AS produits_avec_avis
# MAGIC
# MAGIC FROM workspace.silver.livres_couple
# MAGIC
# MAGIC UNPIVOT (
# MAGIC     presence FOR niche IN (
# MAGIC         defis,
# MAGIC         quiz,
# MAGIC         enigmes,
# MAGIC         activites_maison,
# MAGIC         communication,
# MAGIC         humour,
# MAGIC         romance,
# MAGIC         intimite,
# MAGIC         saisonnier
# MAGIC     )
# MAGIC )
# MAGIC
# MAGIC WHERE presence = 1
# MAGIC
# MAGIC GROUP BY niche;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT *
# MAGIC FROM workspace.gold.analyse_niches
# MAGIC ORDER BY nombre_produits DESC;
19. ## Analyse concurrentielle Gold
# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.gold.analyse_concurrents
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC SELECT
# MAGIC     asin,
# MAGIC     title,
# MAGIC     price_eur,
# MAGIC     average_rating,
# MAGIC     review_count,
# MAGIC     thumbnail,
# MAGIC     link_clean,
# MAGIC     activites_maison,
# MAGIC
# MAGIC     DENSE_RANK() OVER (
# MAGIC         ORDER BY review_count DESC NULLS LAST
# MAGIC     ) AS rang_popularite,
# MAGIC
# MAGIC     CASE
# MAGIC         WHEN price_eur IS NULL THEN 'Non renseigné'
# MAGIC         WHEN price_eur < 10 THEN 'Economique'
# MAGIC         WHEN price_eur < 15 THEN 'Intermediaire'
# MAGIC         WHEN price_eur < 20 THEN 'Premium'
# MAGIC         ELSE 'Haut de gamme'
# MAGIC     END AS segment_prix
# MAGIC
# MAGIC FROM workspace.silver.livres_couple;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC     title,
# MAGIC     price_eur,
# MAGIC     average_rating,
# MAGIC     review_count,
# MAGIC     rang_popularite,
# MAGIC     segment_prix
# MAGIC FROM workspace.gold.analyse_concurrents
# MAGIC WHERE activites_maison = 1
# MAGIC ORDER BY rang_popularite
# MAGIC LIMIT 20;