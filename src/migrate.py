import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MIGRATIONS = [
    ("0001_create_overdose_specific_drugs", os.path.join(BASE_DIR, "migrations/0001_create_overdose_specific_drugs.sql")),
    ("0002_create_overdose_state_monthly", os.path.join(BASE_DIR, "migrations/0002_create_overdose_state_monthly.sql")),
    ("0003_create_overdose_county", os.path.join(BASE_DIR, "migrations/0003_create_overdose_county.sql")),
    ("0004_create_overdose_by_drug_type", os.path.join(BASE_DIR, "migrations/0004_create_overdose_by_drug_type.sql")),
    ("0005_create_ingestion_log", os.path.join(BASE_DIR, "migrations/0005_create_ingestion_log.sql")),
]

def run_migrations():
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD')
    )
    cursor = conn.cursor()

    # Create migrations tracking table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS migrations_log (
            id SERIAL PRIMARY KEY,
            migration_name VARCHAR(200) UNIQUE NOT NULL,
            applied_at TIMESTAMP DEFAULT NOW()
        );
    """)
    conn.commit()

    for name, path in MIGRATIONS:
        cursor.execute(
            "SELECT id FROM migrations_log WHERE migration_name = %s", (name,)
        )
        if cursor.fetchone():
            print(f"⏭️  Skipping {name} — already applied")
            continue

        print(f"▶️  Applying {name}...")
        with open(path, 'r') as f:
            sql = f.read()

        cursor.execute(sql)
        cursor.execute(
            "INSERT INTO migrations_log (migration_name) VALUES (%s)", (name,)
        )
        conn.commit()
        print(f"✅ {name} applied")

    cursor.close()
    conn.close()
    print("\n✅ All migrations complete")

if __name__ == "__main__":
    run_migrations()