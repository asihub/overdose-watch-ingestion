CREATE TABLE overdose_county (
    id SERIAL PRIMARY KEY,
    fips VARCHAR(10) NOT NULL,
    fips_state VARCHAR(5),
    state VARCHAR(100),
    county VARCHAR(200),
    year INTEGER NOT NULL,
    population INTEGER,
    death_rate NUMERIC(10,6),
    standard_deviation NUMERIC(10,6),
    lower_95ci NUMERIC(10,6),
    upper_95ci NUMERIC(10,6),
    urban_rural VARCHAR(50),
    census_division VARCHAR(10),
    ingested_at TIMESTAMP DEFAULT NOW()
);