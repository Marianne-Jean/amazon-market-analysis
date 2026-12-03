
-- ============================================================
-- Projet : Étude de marché Amazon
-- Étape 12 : Création de la table Gold analyse concurrentielle
-- ============================================================

-- Objectifs :
-- - Identifier les principaux concurrents
-- - Classer les produits selon leur popularité
-- - Segmenter les produits selon leur prix
-- - Analyser le positionnement tarifaire des concurrents
-- - Alimenter le tableau de bord Power BI
--
-- Statut : pipeline principal
-- Environnement : Databricks SQL
-- Source : workspace.silver.livres_couple
-- Destination : workspace.gold.analyse_concurrents
-- Granularité : une ligne par produit (ASIN)


-- ============================================================
-- 1. CRÉATION DE LA TABLE GOLD ANALYSE CONCURRENTIELLE
-- ============================================================

CREATE OR REPLACE TABLE workspace.gold.analyse_concurrents
USING DELTA
AS

SELECT

    -- Informations descriptives des produits
    asin,
    title,
    price_eur,
    average_rating,
    review_count,
    thumbnail,
    link_clean,
    activites_maison,

    -- Classement des produits selon le nombre d'évaluations
    -- Les produits ex aequo obtiennent le même rang
    -- Les valeurs NULL sont placées en fin de classement

    DENSE_RANK() OVER (
        ORDER BY review_count DESC NULLS LAST
    ) AS rang_popularite,

    -- Segmentation tarifaire des produits

    CASE
        WHEN price_eur IS NULL THEN 'Non renseigné'
        WHEN price_eur < 10 THEN 'Economique'
        WHEN price_eur < 15 THEN 'Intermediaire'
        WHEN price_eur < 20 THEN 'Premium'
        ELSE 'Haut de gamme'
    END AS segment_prix

FROM workspace.silver.livres_couple;


-- ============================================================
-- 2. ANALYSE DES PRINCIPAUX CONCURRENTS
-- ============================================================

-- Sélection des 20 produits les mieux classés
-- dans la niche des activités à la maison

SELECT
    title,
    price_eur,
    average_rating,
    review_count,
    rang_popularite,
    segment_prix

FROM workspace.gold.analyse_concurrents

WHERE activites_maison = 1

ORDER BY rang_popularite

LIMIT 20;


-- ============================================================
-- 3. LIMITES DE L'ANALYSE CONCURRENTIELLE
-- ============================================================

-- Le classement repose sur le nombre d'évaluations,
-- et non sur le nombre de ventes ou le chiffre d'affaires.
--
-- Les seuils de segmentation tarifaire sont définis
-- dans le cadre de cette étude de marché.
--
-- Le classement est calculé sur l'ensemble des produits
-- avant le filtrage de la niche activités à la maison.
--
-- En cas d'égalité de rang, LIMIT 20 ne garantit pas
-- la sélection des mêmes produits à chaque exécution.
