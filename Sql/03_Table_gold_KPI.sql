
-- ============================================================
-- Projet : Étude de marché Amazon
-- Étape 10 : Création de la table Gold KPI marché
-- ============================================================

-- Objectifs :
-- - Calculer les indicateurs globaux du marché
-- - Analyser les prix et les évaluations des produits
-- - Centraliser les KPI dans une table analytique
-- - Alimenter le tableau de bord Power BI
--
-- Statut : pipeline principal
-- Environnement : Databricks SQL
-- Source : workspace.silver.livres_couple
-- Destination : workspace.gold.kpi_marche
-- Granularité : une ligne pour l'ensemble du marché


-- ============================================================
-- 1. CRÉATION DE LA TABLE GOLD KPI
-- ============================================================

CREATE OR REPLACE TABLE workspace.gold.kpi_marche
USING DELTA
AS

SELECT

    -- Nombre total de produits
    COUNT(*) AS nombre_produits,

    -- Prix moyen du marché
    ROUND(AVG(price_eur), 2) AS prix_moyen,

    -- Prix minimum observé
    MIN(price_eur) AS prix_minimum,

    -- Prix maximum observé
    MAX(price_eur) AS prix_maximum,

    -- Moyenne des notes des produits
    ROUND(AVG(average_rating), 2) AS note_moyenne,

    -- Nombre total d'évaluations
    SUM(review_count) AS total_evaluations

FROM workspace.silver.livres_couple;


-- ============================================================
-- 2. VÉRIFICATION DES RÉSULTATS
-- ============================================================

SELECT *
FROM workspace.gold.kpi_marche;


-- ============================================================
-- 3. LIMITES DES INDICATEURS
-- ============================================================

-- Les fonctions AVG, MIN, MAX et SUM ignorent les valeurs NULL.
--
-- La note moyenne n'est pas pondérée par le nombre
-- d'évaluations de chaque produit.
--
-- Le nombre d'évaluations ne correspond pas au nombre de ventes.
--
-- Les indicateurs représentent uniquement les produits
-- collectés et retenus dans le périmètre de l'étude.
```
