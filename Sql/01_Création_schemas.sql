
-- ============================================================
-- Projet : Étude de marché Amazon
-- Étape 08 : Création des schémas de l'architecture Medallion
-- ============================================================

-- Objectifs :
-- - Organiser les données dans le catalogue workspace
-- - Créer les trois couches Bronze, Silver et Gold
-- - Vérifier la disponibilité des schémas
--
-- Statut : pipeline principal
-- Environnement : Databricks SQL / Unity Catalog
-- Prérequis : catalogue workspace existant


-- ============================================================
-- 1. CRÉATION DU SCHÉMA BRONZE
-- ============================================================

-- Stockage des données brutes

CREATE SCHEMA IF NOT EXISTS workspace.bronze;


-- ============================================================
-- 2. CRÉATION DU SCHÉMA SILVER
-- ============================================================

-- Stockage des données nettoyées et structurées

CREATE SCHEMA IF NOT EXISTS workspace.silver;


-- ============================================================
-- 3. CRÉATION DU SCHÉMA GOLD
-- ============================================================

-- Stockage des indicateurs et des tables analytiques

CREATE SCHEMA IF NOT EXISTS workspace.gold;


-- ============================================================
-- 4. VÉRIFICATION DES SCHÉMAS
-- ============================================================

SHOW SCHEMAS IN workspace;

