CREATE TABLE overdose_state_monthly (
    id SERIAL PRIMARY KEY,
    state VARCHAR(2) NOT NULL,
    state_name VARCHAR(100),
    year INTEGER NOT NULL,
    month VARCHAR(20) NOT NULL,
    period VARCHAR(50),
    indicator VARCHAR(100),
    percent_complete NUMERIC(5,2),
    percent_pending_investigation NUMERIC(5,2),
    footnote TEXT,
    footnote_symbol VARCHAR(10),
    ingested_at TIMESTAMP DEFAULT NOW()
);