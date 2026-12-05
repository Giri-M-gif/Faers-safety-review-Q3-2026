from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.types import VARCHAR, Float

BASE = Path(__file__).resolve().parent.parent
clean = BASE / "Data" / "clean"

# --- Block 1: connection ---
url = URL.create(
    "mysql+pymysql",
    username="root",
    password="YOUR_PASSWORD",
    host="localhost",
    port=3306,
    database="faers_db",
)
engine = create_engine(url)

with engine.connect() as conn:
    print(conn.execute(text("SELECT DATABASE()")).fetchone())

    # --- Block 2: load DEMO ---
    demo = pd.read_csv(clean / "demo_clean.csv", dtype=str)
    demo["age_years"] = pd.to_numeric(demo["age_years"], errors="coerce")

    demo.to_sql("demo", engine, if_exists="replace", index=False, chunksize=20000,
                dtype={"primaryid": VARCHAR(20), "caseid": VARCHAR(20),
                       "age_years": Float(), "sex": VARCHAR(5),
                       "occr_country": VARCHAR(10), "event_dt": VARCHAR(10)})
    print("demo loaded:", len(demo))

    # --- Block 3: load REAC ---
    reac = pd.read_csv(clean / "reac_clean.csv", dtype=str)

    reac.to_sql("reac", engine, if_exists="replace", index=False, chunksize=20000,
                dtype={"primaryid": VARCHAR(20), "pt": VARCHAR(255)})
    print("reac loaded:", len(reac))

    # --- Block 4: load OUTC ---
    outc = pd.read_csv(clean / "outc_clean.csv", dtype=str)

    outc.to_sql("outc", engine, if_exists="replace", index=False, chunksize=20000,
                dtype={"primaryid": VARCHAR(20), "outc_cod": VARCHAR(5)})
    print("outc loaded:", len(outc))

    # --- Block 5: load DRUG (largest, takes longest) ---
    drug = pd.read_csv(clean / "drug_clean.csv", dtype=str)

    drug.to_sql("drug", engine, if_exists="replace", index=False, chunksize=20000,
                dtype={"primaryid": VARCHAR(20), "drug_seq": VARCHAR(10),
                       "role_cod": VARCHAR(5), "drugname": VARCHAR(500),
                       "prod_ai": VARCHAR(500)})
    print("drug loaded:", len(drug))

    print("\nAll tables loaded into faers_db")