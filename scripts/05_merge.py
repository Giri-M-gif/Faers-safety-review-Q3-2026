from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent
raw = BASE / "Data" / "raw"

# --- Block 1: drug table (primary suspect only) ---
drug = pd.read_csv(raw / "DRUG26Q3.txt", sep="$", dtype=str, encoding="latin-1",
                   usecols=["primaryid", "role_cod", "prod_ai"], low_memory=False)

ps = drug[drug["role_cod"] == "PS"].copy()
ps["drug"] = ps["prod_ai"].str.upper().str.strip()
ps = ps.dropna(subset=["drug"])          # remove rows with no active ingredient

ps_pairs = ps[["primaryid", "drug"]].drop_duplicates()
print("PS rows:", len(ps), "-> unique report-drug pairs:", len(ps_pairs))

# --- Block 2: reaction table ---
reac = pd.read_csv(raw / "REAC26Q3.txt", sep="$", dtype=str, encoding="latin-1",
                   usecols=["primaryid", "pt"], low_memory=False)
print("Reaction rows:", len(reac))

# --- Block 3: merge ---
merged = ps_pairs.merge(reac, on="primaryid", how="inner")

print("Before: drug pairs =", len(ps_pairs), "| reactions =", len(reac))
print("After merge:", len(merged))
print(merged.head())

# --- Block 4: choose a drug ---
# Top 15 drugs, counted by number of different reports
top_drugs = (merged.groupby("drug")["primaryid"].nunique()
                   .sort_values(ascending=False)
                   .head(15))
print("\nTop 15 drugs by reports:")
print(top_drugs)

# By default we use the most frequent drug.
# To choose another, replace the line below with: drug_name = "NAME FROM THE LIST"
drug_name = top_drugs.index[0]

# --- Block 5: one drug in detail ---
one = merged[merged["drug"] == drug_name]
n_reports = one["primaryid"].nunique()
print("\n", drug_name, "-> reports:", n_reports)

if n_reports == 0:
    print("No reports found for:", repr(drug_name))
    print("Copy the name exactly from the printed list above.")
    raise SystemExit

top_reac = (one.groupby("pt")["primaryid"].nunique()
               .sort_values(ascending=False)
               .head(10))

result = top_reac.to_frame("reports")
result["% of this drug's reports"] = (result["reports"] / n_reports * 100).round(1)
print(result)

# --- Block 6: chart ---
result["reports"].sort_values().plot(kind="barh")
plt.title(f"Top reported side effects: {drug_name}")
plt.xlabel("Number of reports")
plt.ylabel("Side effect")
plt.tight_layout()
plt.show()