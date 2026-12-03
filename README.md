# 📚 Étude de marché et analyse concurrentielle sur Amazon

## 1. Contexte du projet

Ce projet s'inscrit dans le cadre d'une étude de marché préalable à la création d'un livre de jeux destiné aux couples.
L'objectif est d'exploiter les données des produits disponibles sur Amazon afin de mieux comprendre le marché, d'analyser la concurrence et d'identifier des opportunités de positionnement.

## 2. Objectifs

- Comprendre la structure du marché.
- Identifier les principales niches.
- Analyser les prix et les évaluations des produits.
- Étudier le positionnement des concurrents.
- Identifier des opportunités commerciales.
- Construire un tableau de bord d'aide à la décision.

## 3. Technologies utilisées

Outil & Utilisation 

- Python : Collecte, nettoyage et préparation des données
- Databricks : Stockage et traitement des données
- SQL : Transformation, agrégation et calcul des KPI
- Power BI : Visualisation et analyse interactive
- GitHub : Documentation et partage du projet

## 4. Architecture du projet

Le projet repose sur une architecture Medallion composée de trois couches :
- Bronze : stockage des données brutes.
- Silver : nettoyage, filtrage et structuration des données.
- Gold : agrégation des données et préparation des indicateurs métiers.

## 5. Préparation des données

- Nombre de produits collectés : 876
- Nombre de produits après nettoyage et déduplication, avant filtrage de pertinence : 415
- Nombre de produits retenus pour l'analyse : 380
- Nombre de niches identifiées : 9

## 6. Principaux résultats

Indicateur & Résultat 
- Nombre de produits analysés : 380
- Prix moyen : 14,12 €
- Prix minimum : 0,99 €
- Prix maximum : 61,98 €
- Note moyenne : 4,42/5
- Nombre total d'évaluations : 31 795
- Nombre de niches : 9

## 7. Tableau de bord Power BI

Le rapport est organisé en trois pages :
- Vue globale du marché
- Analyse des niches et des opportunités
- Analyse concurrentielle

Le tableau de bord interactif permet d'explorer le marché des livres de jeux pour couple à travers trois pages d'analyse.

### 1. Vue d'ensemble du marché

Présentation des principaux KPI, de la répartition des produits par niche et de leur segmentation tarifaire.
![Vue d'ensemble](Images/01_Vue_ensemble.png)

### 2. Analyse des niches et opportunités

Comparaison des niches selon leur popularité, leur niveau de concurrence et leur positionnement tarifaire.
![Niches et opportunités](Images/02_Niches_opportunites.png)

### 3. Analyse concurrentielle

Identification des principaux concurrents, analyse des prix et classement des produits selon leur nombre d'évaluations.
![Analyse concurrentielle](Images/03_Analyse_concurrentielle.png)

### 4. Focus sur la matrice d'opportunité

Visualisation complémentaire permettant de comparer les niches et d'orienter le positionnement du futur produit.
![Matrice d'opportunité](Images/04_Matrice_d_opportunite.png)


## 8. Limites de l'analyse

- Les données correspondent à un échantillon de produits collectés sur Amazon.
- Un produit peut appartenir à plusieurs niches.
- Le nombre d'évaluations constitue un indicateur indirect de popularité et non un volume de ventes.
- Les prix et les évaluations peuvent évoluer dans le temps.

## 9. État du projet

- [x] Collecte des données
- [x] Nettoyage et préparation
- [x] Architecture Medallion
- [x] Analyse SQL
- [x] Visualisation Power BI
- [x] Publication des scripts
- [x] Documentation technique détaillée
- [x] Publication des visuels du tableau de bord


## Documentation technique

La documentation détaillée du pipeline, des dépendances et de l'architecture des données est disponible dans le fichier [Documentation technique](docs/documentation_technique.md).
Les bibliothèques Python nécessaires sont répertoriées dans le fichier [requirements.txt](requirements.txt).

## Source et disponibilité des données

Les données ont été collectées à partir des résultats de recherche Amazon France via SerpApi.
La collecte a permis d'obtenir 876 enregistrements bruts, conduisant à un échantillon final de 380 produits uniques après nettoyage et filtrage.
Les données sources ne sont pas redistribuées publiquement dans l'attente de la vérification des droits applicables. Le dépôt présente le code, la méthodologie et les résultats de l'analyse.

## Reproductibilité

Le projet a été développé dans un environnement Databricks, puis connecté à Power BI.
Les scripts sont documentés séparément et partagent certaines variables. Leur ordre d'exécution est précisé dans la documentation technique.
Les scripts séparés n'ont pas encore été testés de bout en bout sous cette forme.
Les résultats correspondent à une étude ponctuelle du marché et peuvent évoluer lors d'une nouvelle collecte.
