CREATE TABLE overdose_by_drug_type (
    id SERIAL PRIMARY KEY,
    year INTEGER NOT NULL,
    indicator VARCHAR(200),
    panel VARCHAR(200),
    unit VARCHAR(200),
    stub_name VARCHAR(100),
    stub_label VARCHAR(200),
    age VARCHAR(50),
    estimate NUMERIC(10,4),
    ingested_at TIMESTAMP DEFAULT NOW()
);