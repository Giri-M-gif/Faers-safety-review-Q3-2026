from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
raw = BASE / "Data" / "raw"
clean = BASE / "Data" / "clean"

# =========================
# Block 1: clean DEMO
# =========================
demo_cols = ["primaryid", "caseid", "caseversion", "age", "age_cod",
             "sex", "occr_country", "event_dt"]
demo = pd.read_csv(raw / "DEMO26Q3.txt", sep="$", dtype=str,
                   encoding="latin-1", usecols=demo_cols, low_memory=False)
print("DEMO rows before:", len(demo))

# 1a. keep only the latest version of each case
demo["caseversion"] = pd.to_numeric(demo["caseversion"], errors="coerce")
demo = demo.sort_values(["caseid", "caseversion"])
demo = demo.drop_duplicates(subset="caseid", keep="last")
print("DEMO rows after keeping latest version:", len(demo))

# 1b. tidy sex: keep M and F, everything else becomes UNK
demo["sex"] = demo["sex"].where(demo["sex"].isin(["M", "F"]), "UNK")

# 1c. convert age to years
to_years = {"YR": 1, "MON": 1/12, "WK": 1/52, "DY": 1/365, "DEC": 10, "HR": 1/8760}
demo["age_num"] = pd.to_numeric(demo["age"], errors="coerce")
demo["age_years"] = demo["age_num"] * demo["age_cod"].map(to_years)

# ages outside 0-120 are impossible, so turn them into missing
demo["age_years"] = demo["age_years"].where(demo["age_years"].between(0, 120))
demo["age_years"] = demo["age_years"].round(1)

# 1d. keep only the columns we want to save
demo_clean = demo[["primaryid", "caseid", "age_years", "sex",
                   "occr_country", "event_dt"]]
print(demo_clean["sex"].value_counts())
print(demo_clean["age_years"].describe())

# the report IDs that survived: we use these to filter the other tables
keep_ids = set(demo_clean["primaryid"])

# =========================
# Block 2: clean REAC
# =========================
reac = pd.read_csv(raw / "REAC26Q3.txt", sep="$", dtype=str,
                   encoding="latin-1", usecols=["primaryid", "pt"],
                   low_memory=False)
print("\nREAC rows before:", len(reac))
reac_clean = reac[reac["primaryid"].isin(keep_ids)].dropna(subset=["pt"])
reac_clean = reac_clean.drop_duplicates()
print("REAC rows after:", len(reac_clean))

# =========================
# Block 3: clean DRUG
# =========================
drug_cols = ["primaryid", "drug_seq", "role_cod", "drugname", "prod_ai"]
drug = pd.read_csv(raw / "DRUG26Q3.txt", sep="$", dtype=str,
                   encoding="latin-1", usecols=drug_cols, low_memory=False)
print("\nDRUG rows before:", len(drug))
drug_clean = drug[drug["primaryid"].isin(keep_ids)].copy()
drug_clean["drugname"] = drug_clean["drugname"].str.upper().str.strip()
drug_clean["prod_ai"] = drug_clean["prod_ai"].str.upper().str.strip()
print("DRUG rows after:", len(drug_clean))

# =========================
# Block 4: clean OUTC
# =========================
outc = pd.read_csv(raw / "OUTC26Q3.txt", sep="$", dtype=str,
                   encoding="latin-1", usecols=["primaryid", "outc_cod"],
                   low_memory=False)
print("\nOUTC rows before:", len(outc))
outc_clean = outc[outc["primaryid"].isin(keep_ids)].drop_duplicates()
print("OUTC rows after:", len(outc_clean))

# =========================
# Block 5: save
# =========================
demo_clean.to_csv(clean / "demo_clean.csv", index=False)
reac_clean.to_csv(clean / "reac_clean.csv", index=False)
drug_clean.to_csv(clean / "drug_clean.csv", index=False)
outc_clean.to_csv(clean / "outc_clean.csv", index=False)
print("\nSaved 4 files to Data/clean")