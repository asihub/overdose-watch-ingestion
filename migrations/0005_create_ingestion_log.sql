CREATE TABLE ingestion_log (
    id SERIAL PRIMARY KEY,
    source_name VARCHAR(100) NOT NULL,
    ingested_at TIMESTAMP DEFAULT NOW(),
    records_count INTEGER,
    status VARCHAR(20),
    error_message TEXT
);