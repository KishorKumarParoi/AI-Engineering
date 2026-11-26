-- Enable pgvector for semantic food embedding retrieval
CREATE EXTENSION IF NOT EXISTS vector;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id VARCHAR PRIMARY KEY,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    full_name VARCHAR,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Profiles table
CREATE TABLE IF NOT EXISTS profiles (
    id VARCHAR PRIMARY KEY,
    user_id VARCHAR UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    age INTEGER NOT NULL,
    gender VARCHAR NOT NULL,
    height_cm DOUBLE PRECISION NOT NULL,
    weight_kg DOUBLE PRECISION NOT NULL,
    body_fat_percentage DOUBLE PRECISION,
    activity_level VARCHAR DEFAULT 'moderate',
    goal VARCHAR DEFAULT 'fat_loss_moderate',
    training_days_per_week INTEGER DEFAULT 4,
    target_calories INTEGER NOT NULL,
    target_protein_g DOUBLE PRECISION NOT NULL,
    target_carbs_g DOUBLE PRECISION NOT NULL,
    target_fats_g DOUBLE PRECISION NOT NULL,
    target_fiber_g DOUBLE PRECISION NOT NULL,
    target_water_liters DOUBLE PRECISION NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Meal logs table
CREATE TABLE IF NOT EXISTS meal_logs (
    id VARCHAR PRIMARY KEY,
    user_id VARCHAR REFERENCES users(id) ON DELETE CASCADE,
    log_date DATE DEFAULT CURRENT_DATE,
    meal_type VARCHAR NOT NULL,
    title VARCHAR NOT NULL,
    calories INTEGER NOT NULL,
    protein_g DOUBLE PRECISION DEFAULT 0.0,
    carbs_g DOUBLE PRECISION DEFAULT 0.0,
    fats_g DOUBLE PRECISION DEFAULT 0.0,
    fiber_g DOUBLE PRECISION DEFAULT 0.0,
    image_url VARCHAR,
    detected_items JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Seed Reference Foods
CREATE TABLE IF NOT EXISTS food_items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    portion_grams DOUBLE PRECISION DEFAULT 100.0,
    calories INTEGER NOT NULL,
    protein_g DOUBLE PRECISION NOT NULL,
    carbs_g DOUBLE PRECISION NOT NULL,
    fats_g DOUBLE PRECISION NOT NULL,
    fiber_g DOUBLE PRECISION DEFAULT 0.0
);

INSERT INTO food_items (name, portion_grams, calories, protein_g, carbs_g, fats_g, fiber_g) VALUES
('Chicken Breast (Skinless, Grilled)', 100.0, 165, 31.0, 0.0, 3.6, 0.0),
('Atlantic Salmon (Cooked)', 100.0, 206, 22.0, 0.0, 12.3, 0.0),
('Whole Eggs (Boiled)', 100.0, 155, 13.0, 1.1, 11.0, 0.0),
('Egg Whites (Cooked)', 100.0, 52, 11.0, 0.7, 0.2, 0.0),
('Rolled Oats (Dry)', 100.0, 389, 16.9, 66.3, 6.9, 10.6),
('Brown Rice (Cooked)', 100.0, 112, 2.6, 23.5, 0.9, 1.8),
('Sweet Potato (Baked)', 100.0, 90, 2.0, 20.7, 0.1, 3.3),
('Broccoli (Steamed)', 100.0, 35, 2.4, 7.2, 0.4, 2.6),
('Avocado (Fresh)', 100.0, 160, 2.0, 8.5, 14.7, 6.7),
('Extra Virgin Olive Oil', 100.0, 884, 0.0, 0.0, 100.0, 0.0),
('Greek Yogurt (Nonfat Plain)', 100.0, 59, 10.0, 3.6, 0.4, 0.0),
('Whey Protein Isolate', 100.0, 370, 85.0, 3.0, 1.0, 0.0),
('Almonds (Raw)', 100.0, 579, 21.2, 21.6, 49.9, 12.5),
('Banana (Fresh)', 100.0, 89, 1.1, 22.8, 0.3, 2.6),
('Blueberries (Fresh)', 100.0, 57, 0.7, 14.5, 0.3, 2.4)
ON CONFLICT DO NOTHING;
