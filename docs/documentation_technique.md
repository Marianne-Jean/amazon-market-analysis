# Documentation technique

## 1. Environnement de travail

- Python
- Pandas
- PySpark
- Databricks
- Unity Catalog
- Delta Lake
- SQL
- Power BI Desktop
- SerpApi

## 2. Prérequis techniques

- Disposer d'un environnement Databricks avec une session Spark,
- Disposer d'un catalogue workspace et des droits de création des schémas et des tables,
- Disposer d'une clé API SerpApi valide pour effectuer une nouvelle collecte
- Disposer de Power BI Desktop pour la visualisation.

Les bibliothèques Python nécessaires sont répertoriées dans le fichier requirements.txt.

## 3. Ordre d'exécution du pipeline principal

Ordre ; Traitement ; Entrée ; Sortie ,
--- ; --- ; --- ; --- ;
- 1 : Collecte Amazon ; API SerpApi ; df_raw ,
- 2 : Nettoyage des données ; df_raw ; df_clean ,
- 3 : Classification des niches ; df_clean ; df_clean enrichi, categories ,
- 4 : Filtrage de pertinence ; df_clean ; df_final ,
- 5 : Création des schémas SQL ; Catalogue workspace ; Schémas Bronze, Silver et Gold ,
- 6 : Ingestion PySpark ; df_raw, df_final ; Tables Bronze et Silver ,
- 7 : Contrôle de volumétrie ; Tables Bronze et Silver ; Nombre de lignes ,
- 8 : Calcul des KPI ; Table Silver ; gold.kpi_marche ,
- 9 : Analyse des niches ; Table Silver ; gold.analyse_niches ,
- 10 : Analyse concurrentielle ; Table Silver ; gold.analyse_concurrents ,
- 11 : Visualisation ; Tables Silver et Gold ; Dashboard Power BI ,

## 4. Scripts exploratoires

Les scripts exploratoires documentent les expérimentations et les analyses préliminaires :
- Importation et exploration des API,
- Exploration et analyse statistique avec Pandas,
- Exploration SQL et calcul des premiers KPI,
Ces scripts ne sont pas indispensables au fonctionnement du pipeline principal.

## 5. Dépendances entre les scripts

Les scripts Python ont été extraits d'un notebook Databricks initial et documentés séparément afin de faciliter leur lecture.
Certains scripts partagent des variables et des DataFrames créés lors des étapes précédentes.
Ils doivent être exécutés séquentiellement dans un environnement partageant le même contexte Python et Spark.
Ils ne constituent pas encore des programmes autonomes.
Le notebook général conserve l'enchaînement initial des traitements.
Les requêtes SQL utilisant une vue temporaire nécessitent la même session Spark que celle ayant créé cette vue.

## 6. Architecture Medallion

### Bronze

- Table : workspace.bronze.amazon_raw,
- Contenu : données brutes au format JSON,
- Granularité : un enregistrement collecté,
- Volumétrie : 876 lignes.

### Silver

- Table : workspace.silver.livres_couple,
- Contenu : données nettoyées, classifiées et filtrées,
- Granularité : un produit unique identifié par son ASIN,
- Volumétrie : 380 produits.

### Gold

- Table ; Granularité ; Volumétrie ,
- --- ; --- ; --- ,
- kpi_marche ; Une ligne pour le marché étudié ; 1 ,
- analyse_niches ; Une ligne par niche ; 9 ,
- analyse_concurrents ; Une ligne par produit ; 380 ,

## 7. Contrôles de qualité des données

- Analyse des valeurs manquantes,
- Suppression des doublons selon l'ASIN,
- Sélection des colonnes pertinentes,
- Classification des produits par expressions régulières,
- Filtrage des produits hors périmètre,
- Contrôle de la volumétrie Bronze et Silver.

## 8. Sécurité et confidentialité

Les clés API sont saisies dynamiquement et ne doivent pas être enregistrées directement dans les scripts.
Les données sources ne sont pas redistribuées publiquement dans l'attente de la vérification des droits applicables.
Les fichiers sensibles sont exclus du suivi Git à l'aide du fichier .gitignore.

## 9. Reproductibilité et limites

Une nouvelle collecte peut produire des résultats différents selon la date, les mots-clés et l'évolution du catalogue Amazon.
Les scripts séparés ont fait l'objet d'une revue documentaire, mais n'ont pas encore été testés de bout en bout sous cette forme.
Les versions exactes des bibliothèques Python restent à documenter.
Les modes overwrite et CREATE OR REPLACE remplacent les données ou tables existantes.
La classification repose sur les titres des produits. Un produit peut appartenir à plusieurs niches.
Le nombre d'évaluations constitue un indicateur indirect de popularité et ne représente pas le nombre de ventes.
