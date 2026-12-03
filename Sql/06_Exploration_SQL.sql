
-- ============================================================
-- Projet : Étude de marché Amazon
-- Exploration des données et calcul des premiers KPI en SQL
-- ============================================================

-- Objectifs :
-- - Explorer les données disponibles dans Spark
-- - Vérifier la structure des données
-- - Calculer les premiers indicateurs du marché en SQL
-- - Identifier le catalogue et le schéma actifs
--
-- Statut : phase exploratoire
-- Environnement : Databricks SQL
-- Source : vue temporaire livres_couple
--
-- Prérequis : création de la vue temporaire
-- dans la même session Spark


-- ============================================================
-- 1. EXPLORATION DES DONNÉES
-- ============================================================

-- Affichage d'un échantillon de 10 enregistrements

SELECT *
FROM livres_couple
LIMIT 10;


-- ============================================================
-- 2. CALCUL DES PREMIERS KPI DU MARCHÉ
-- ============================================================

SELECT

    -- Nombre total de produits
    COUNT(*) AS nombre_produits,

    -- Indicateurs de prix
    ROUND(AVG(price_eur), 2) AS prix_moyen,
    MIN(price_eur) AS prix_minimum,
    MAX(price_eur) AS prix_maximum,

    -- Indicateurs de satisfaction et de popularité
    ROUND(AVG(average_rating), 2) AS note_moyenne,
    SUM(review_count) AS total_evaluations

FROM livres_couple;


-- ============================================================
-- 3. VÉRIFICATION DE L'ENVIRONNEMENT DATABRICKS
-- ============================================================

-- Identification du catalogue et du schéma actifs

SELECT
    current_catalog() AS catalogue_actif,
    current_schema() AS schema_actif;


-- ============================================================
-- 4. LIMITES DE CETTE PHASE EXPLORATOIRE
-- ============================================================

-- Les requêtes utilisent une vue temporaire Spark.
-- Cette vue n'est pas persistante entre les sessions.
--
-- Les indicateurs définitifs sont stockés dans
-- la table workspace.gold.kpi_marche.
