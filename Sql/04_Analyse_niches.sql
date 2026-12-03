
-- ============================================================
-- Projet : Étude de marché Amazon
-- Étape 11 : Création de la table Gold analyse des niches
-- ============================================================

-- Objectifs :
-- - Transformer les colonnes de classification en lignes
-- - Calculer les indicateurs statistiques par niche
-- - Comparer les différents segments du marché
-- - Identifier les opportunités commerciales
-- - Alimenter le tableau de bord Power BI
--
-- Statut : pipeline principal
-- Environnement : Databricks SQL
-- Source : workspace.silver.livres_couple
-- Destination : workspace.gold.analyse_niches
-- Granularité : une ligne par niche représentée


-- ============================================================
-- 1. CRÉATION DE LA TABLE GOLD ANALYSE DES NICHES
-- ============================================================

CREATE OR REPLACE TABLE workspace.gold.analyse_niches
USING DELTA
AS

SELECT
    niche,

    -- Nombre de produits distincts par niche
    COUNT(DISTINCT asin) AS nombre_produits,

    -- Indicateurs de prix
    ROUND(AVG(price_eur), 2) AS prix_moyen,
    ROUND(MEDIAN(price_eur), 2) AS prix_median,

    -- Indicateurs de satisfaction et de popularité
    ROUND(AVG(average_rating), 2) AS note_moyenne,
    SUM(review_count) AS total_evaluations,
    MEDIAN(review_count) AS mediane_evaluations,

    -- Nombre de produits avec un nombre d'évaluations renseigné
    COUNT(review_count) AS produits_avec_avis

FROM workspace.silver.livres_couple


-- ============================================================
-- 2. TRANSFORMATION DES COLONNES EN LIGNES
-- ============================================================

-- UNPIVOT transforme les neuf colonnes binaires
-- en deux colonnes : niche et presence.

UNPIVOT (
    presence FOR niche IN (
        defis,
        quiz,
        enigmes,
        activites_maison,
        communication,
        humour,
        romance,
        intimite,
        saisonnier
    )
)

-- Conservation des associations produit-niche valides
WHERE presence = 1

-- Agrégation des indicateurs par niche
GROUP BY niche;


-- ============================================================
-- 3. VÉRIFICATION DES RÉSULTATS
-- ============================================================

-- Classement des niches par nombre de produits décroissant

SELECT *
FROM workspace.gold.analyse_niches
ORDER BY nombre_produits DESC;


-- ============================================================
-- 4. LIMITES DE L'ANALYSE
-- ============================================================

-- Un produit peut appartenir à plusieurs niches.
-- Les effectifs des niches ne sont donc pas additifs.
--
-- COUNT(review_count) comptabilise les valeurs non NULL,
-- y compris les éventuelles valeurs égales à zéro.
--
-- Le nombre d'évaluations est un indicateur indirect
-- de popularité et non un indicateur de ventes.
--
-- Les résultats dépendent des règles de classification
-- définies précédemment en Python.
