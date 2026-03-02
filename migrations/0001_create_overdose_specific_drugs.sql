-- depends:

CREATE TABLE overdose_specific_drugs (
    id SERIAL PRIMARY KEY,
    data_as_of TIMESTAMP,
    death_year INTEGER NOT NULL,
    death_month INTEGER NOT NULL,
    jurisdiction VARCHAR(100) NOT NULL,
    drug_involved VARCHAR(100) NOT NULL,
    time_period VARCHAR(50),
    month_ending_date DATE,
    death_count INTEGER,
    ingested_at TIMESTAMP DEFAULT NOW()
);