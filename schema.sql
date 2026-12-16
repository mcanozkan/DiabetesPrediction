-- ==========================================
-- Diabetes Prediction System
-- PostgreSQL Database Schema
-- ==========================================

-- Database: diabetes_prediction
-- Create the database before running this file.

-- ==========================================
-- 1. DIABETES DATA TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS public.diabetes_data (
    id SERIAL PRIMARY KEY,
    pregnancies INTEGER,
    glucose INTEGER,
    blood_pressure INTEGER,
    skin_thickness INTEGER,
    insulin INTEGER,
    bmi NUMERIC(5, 2),
    diabetes_pedigree_function NUMERIC(6, 3),
    age INTEGER,
    outcome INTEGER
);

-- ==========================================
-- 2. PREDICTIONS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS public.predictions (
    prediction_id SERIAL PRIMARY KEY,
    pregnancies INTEGER,
    glucose INTEGER,
    blood_pressure INTEGER,
    skin_thickness INTEGER,
    insulin INTEGER,
    bmi NUMERIC(5, 2),
    diabetes_pedigree_function NUMERIC(6, 3),
    age INTEGER,
    prediction INTEGER NOT NULL,
    probability NUMERIC(7, 6) NOT NULL,
    model_name VARCHAR(50) NOT NULL,
    prediction_date TIMESTAMP WITHOUT TIME ZONE
        DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- END OF DATABASE SCHEMA
-- ==========================================