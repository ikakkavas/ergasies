-- 1. Hosts dimension
CREATE TABLE IF NOT EXISTS dim_hosts (
    host_id BIGINT PRIMARY KEY,
    host_profile_id BIGINT,
    host_name VARCHAR(255)
);

-- 2. Neighbourhood dimension
CREATE TABLE IF NOT EXISTS dim_neighbourhoods (
    neighbourhood_id SERIAL PRIMARY KEY,
    neighbourhood VARCHAR(255) UNIQUE NOT NULL
);

-- 3. Room types dimension
CREATE TABLE IF NOT EXISTS dim_room_types (
    room_type_id SERIAL PRIMARY KEY,
    room_type VARCHAR(100) UNIQUE NOT NULL
);

-- 4. Listings fact table
CREATE TABLE IF NOT EXISTS fact_listings (
    listing_id BIGINT PRIMARY KEY,
    host_id BIGINT REFERENCES dim_hosts(host_id),
    neighbourhood_id INTEGER REFERENCES dim_neighbourhoods(neighbourhood_id),
    room_type_id INTEGER REFERENCES dim_room_types(room_type_id),

    name TEXT,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    price NUMERIC(12,2),
    minimum_nights INTEGER,
    number_of_reviews INTEGER,
    last_review DATE,
    reviews_per_month NUMERIC(10,2),
    calculated_host_listings_count INTEGER,
    availability_365 INTEGER,
    number_of_reviews_ltm INTEGER,
    license TEXT,
    price_outlier BOOLEAN
);
