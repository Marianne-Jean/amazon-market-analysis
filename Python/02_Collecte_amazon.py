
# ============================================================
# Projet : Étude de marché Amazon
# Étape 02 : Collecte automatisée des données via SerpApi
# ============================================================

# Objectifs :
# - Automatiser la collecte des données Amazon France
# - Interroger plusieurs mots-clés
# - Gérer la pagination des résultats
# - Ajouter les métadonnées de collecte
# - Regrouper les résultats dans un DataFrame unique
#
# Statut : pipeline principal
# Résultat : df_raw, destiné à alimenter la couche Bronze


# ============================================================
# 1. IMPORTATION DES BIBLIOTHÈQUES
# ============================================================

import requests
import pandas as pd
import time

from getpass import getpass
from datetime import date
from IPython.display import display


# ============================================================
# 2. AUTHENTIFICATION ET CONFIGURATION DE L'API
# ============================================================

api_key = getpass("Clé API SerpApi : ")

url = "https://serpapi.com/search.json"


# ============================================================
# 3. DÉFINITION DES MOTS-CLÉS DE RECHERCHE
# ============================================================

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

# Liste destinée à stocker les résultats de chaque requête
all_results = []


# ============================================================
# 4. AUTOMATISATION DE LA COLLECTE
# ============================================================

# Parcours des mots-clés et des deux premières pages
for keyword in keywords:
    for page in range(1, 3):

        # 4.1. Configuration des paramètres de recherche

        params = {
            "engine": "amazon",
            "amazon_domain": "amazon.fr",
            "k": keyword,
            "page": page,
            "api_key": api_key
        }

        # 4.2. Exécution de la requête HTTP

        try:
            response = requests.get(
                url, params=params, timeout=60
            )

            # Vérification du statut HTTP
            if response.status_code == 200:

                data = response.json()

                # Vérification des erreurs retournées par l'API
                if "error" in data:
                    print(keyword, page, data["error"])
                    continue

                # 4.3. Transformation du JSON en DataFrame

                temp = pd.json_normalize(
                    data.get("organic_results", [])
                )

                # Ignorer les résultats vides
                if temp.empty:
                    print(keyword, page, "| Aucun résultat")
                    continue

                # 4.4. Ajout des métadonnées de collecte

                temp["keyword"] = keyword
                temp["search_page"] = page
                temp["platform"] = "Amazon"
                temp["marketplace"] = "FR"
                temp["currency"] = "EUR"
                temp["collection_date"] = date.today()

                # 4.5. Stockage des résultats

                all_results.append(temp)

                print(
                    keyword, "| Page", page,
                    "| Résultats :", len(temp)
                )

            else:
                print(
                    keyword, page,
                    "| Erreur HTTP :", response.status_code
                )

        except (requests.RequestException, ValueError):
            print(keyword, page, "| Échec de la requête ou réponse invalide")

        finally:
            # Temporisation entre les requêtes
            time.sleep(1)


# ============================================================
# 5. CONSOLIDATION DES DONNÉES COLLECTÉES
# ============================================================

# Vérification de la présence de résultats
if not all_results:
    raise ValueError("Aucune donnée collectée.")

# Concaténation verticale des DataFrames
df_raw = pd.concat(all_results, ignore_index=True)


# ============================================================
# 6. CONTRÔLE DE LA VOLUMÉTRIE
# ============================================================

print("Nombre total de lignes :", len(df_raw))

if "asin" not in df_raw.columns:
    raise ValueError("La colonne ASIN est absente.")

print(
    "Nombre de produits distincts :",
    df_raw["asin"].nunique()
)

display(df_raw)
