import psycopg2
from db import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS overdose_specific_drugs (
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
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS overdose_state_monthly (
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
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS overdose_county (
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
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS overdose_by_drug_type (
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
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingestion_log (
            id SERIAL PRIMARY KEY,
            source_name VARCHAR(100) NOT NULL,
            ingested_at TIMESTAMP DEFAULT NOW(),
            records_count INTEGER,
            status VARCHAR(20),
            error_message TEXT
        );
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Tables created successfully")

if __name__ == "__main__":
    create_tables()