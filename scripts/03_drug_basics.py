from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
path = BASE / "Data" / "raw" / "DRUG26Q3.txt"

cols = ["primaryid", "drug_seq", "role_cod", "drugname", "prod_ai"]

drug = pd.read_csv(path, sep="$", dtype=str, encoding="latin-1",
                   usecols=cols, low_memory=False)

# --- first look ---
print(drug.shape)
print(drug.head())
print(drug.isna().sum())

# ---  roles ---
print(drug["role_cod"].value_counts(dropna=False))

# --- raw drug names ---
print(drug["drugname"].value_counts().head(10))

# tidy: capital letters + remove extra spaces
drug["drugname_clean"] = drug["drugname"].str.upper().str.strip()
print(drug["drugname_clean"].value_counts().head(10))

# --- Block 4: top 10 primary suspect drugs ---
ps = drug[drug["role_cod"] == "PS"].copy()
print("Primary suspect rows:", len(ps))

ps["prod_ai_clean"] = ps["prod_ai"].str.upper().str.strip()

top_drugs = (ps.groupby("prod_ai_clean")["primaryid"]
               .nunique()
               .sort_values(ascending=False)
               .head(10))
print(top_drugs)

# --- Block 5: chart ---
import matplotlib.pyplot as plt

top_drugs.sort_values().plot(kind="barh")
plt.title("Top 10 primary suspect drugs by reports (Q3 2026)")
plt.xlabel("Number of reports")
plt.ylabel("Active ingredient")
plt.tight_layout()
plt.show()