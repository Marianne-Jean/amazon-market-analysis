# =================================================================================================================================================================
# Projet : Etude de marche Amazon
# Etape 01 : Exploration et collecte de données via API
# =================================================================================================================================================================

# Objectifs :
# - Explorer les sources de données disponibles
# - Tester Google Books API et SerpApi
# - Comprendre la structure des réponses JSON
# - Identifier les variables pertinentes
# - Contrôler la complétude des données
#
# Statut : phase exploratoire
# Ce script n'alimente pas directement les tables finales.

# ==================================================================================================================================================================
# 1. EXPLORATION DE GOOGLE BOOKS API
# ==================================================================================================================================================================

# 1.1. Configuration de la requête
# 1.2. Exécution de la requête HTTP
# 1.3. Analyse de la réponse
# 1.4. Conclusion du test
# ==================================================================================================================================================================

import requests #biblio pr envoyer des requêtes HTTP
import pandas as pd #biblio pr manip des données
from getpass import getpass # Fonction qui permet de demander une info confidentielle en cachant les caractères choisi
from IPython.display import display
from datetime import date

url= "https://www.googleapis.com/books/v1/volumes"
params = {
    "q": "jeux pour couple",
    "maxResults": 40,
    "langRestrict": "fr"
}

response = requests.get(url, params=params, timeout=60)

print(response.status_code)

if response.status_code == 200:
    print(response.text)
else:
    print("Échec de la requête Google Books")

#==============================================================================================================================================================================
# 2. COLLECTE VIA SERPAPI - AMAZON FRANCE
# ==================================================================================================================================================================

# 2.1. Authentification et configuration
# 2.2. Exécution de la requête HTTP
# 2.3. Transformation du JSON en DataFrame
# 2.4. Exploration de la structure des données
# 2.5. Sélection des colonnes pertinentes
# 2.6. Enrichissement et métadonnées de collecte
# 2.7. Contrôle de la complétude des données
# =====================================================================================================================================================================

# COMMAND ----------

# 2.1. Authentification et configuration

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

response.raise_for_status()


# COMMAND ----------

# 2.2. Exécution de la requête HTTP

data = response.json()

df = pd.json_normalize(data.get("organic_results", []))

print("Nombre de produits récupérés :", len(df))

display(df) ## Affichage du tableau dans Databricks


# COMMAND ----------

# 2.3. Transformation du JSON en DataFrame

df.columns.tolist() ## Récupération des noms des colonnes et les convertir en liste python


# COMMAND ----------

# 2.4. Exploration de la structure des données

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
# 2.5. Sélection des colonnes pertinentes

df_books = df.reindex(columns=colonnes).copy()

display(df_books)


# COMMAND ----------

# 2.6. Enrichissement et métadonnées de collecte
# Rajout de colonnes qui permet de contextualiser les données, donc une meilleur traçabilité

df_books["keyword"] = "livre de jeux pour couple"
df_books["platform"] = "Amazon"
df_books["marketplace"] = "FR"
df_books["currency"] = "EUR"
df_books["collection_date"] = date.today()
df_books["search_page"] = 1

display(df_books)


# COMMAND ----------

# 2.7. Contrôle de la complétude des donnéess

qualite = (
    df_books.isna()
    .sum()
    .reset_index(name="missing_values")
    .rename(columns={"index": "column_name"})
)

qualite["missing_pct"] = (
    qualite["missing_values"] / len(df_books) * 100
    if len(df_books) > 0 else float("nan")
)

display(qualite)

# Conclusion du test Google Books :
# La collecte a rencontré une erreur HTTP 429.
# Cette source n'a pas été retenue pour le pipeline final.
# La collecte principale repose sur SerpApi,
# qui permet de récupérer les résultats de recherche Amazon.