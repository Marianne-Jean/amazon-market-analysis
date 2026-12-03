
-- ============================================================
-- Projet : Étude de marché Amazon
-- Étape 09 : Contrôle de la volumétrie des données
-- ============================================================

-- Objectifs :
-- - Vérifier le nombre de lignes dans chaque couche
-- - Contrôler les données après ingestion
-- - Comparer les volumes Bronze et Silver
--
-- Statut : contrôle qualité du pipeline
-- Environnement : Databricks SQL
-- Prérequis : tables Bronze et Silver créées


-- ============================================================
-- 1. CONTRÔLE DE LA VOLUMÉTRIE BRONZE ET SILVER
-- ============================================================

-- Comptage des enregistrements bruts

SELECT
    'Bronze' AS couche,
    COUNT(*) AS nombre_lignes
FROM workspace.bronze.amazon_raw

UNION ALL

-- Comptage des produits nettoyés et filtrés

SELECT
    'Silver' AS couche,
    COUNT(*) AS nombre_lignes
FROM workspace.silver.livres_couple;


-- ============================================================
-- 2. RÉSULTATS DE LA COLLECTE INITIALE
-- ============================================================

-- Bronze : 876 enregistrements
-- Silver : 380 produits
--
-- La diminution du volume s'explique par la déduplication
-- et le filtrage des produits hors périmètre.
