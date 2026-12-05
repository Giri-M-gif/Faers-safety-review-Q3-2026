from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
path = BASE / "Data" / "raw" / "REAC26Q3.txt"

reac = pd.read_csv(path, sep="$", dtype=str, encoding="latin-1", low_memory=False)

# --- Block 1: first look ---
print(reac.shape)
print(reac.columns.tolist())
print(reac.head())
print(reac.isna().sum())

# --- reactions per report ---
print("Total reaction rows:", len(reac))
print("Unique reports:", reac["primaryid"].nunique())
reactions_per_report = reac["primaryid"].value_counts()
print(reactions_per_report.describe())

# --- Block 3: top 10 by mentions ---
top_mentions = reac["pt"].value_counts().head(10)
print(top_mentions)

# --- Block 4: top 10 by unique reports ---
top_reports = reac.groupby("pt")["primaryid"].nunique().sort_values(ascending=False).head(10)
print(top_reports)

# --- Block 5: chart ---
import matplotlib.pyplot as plt

top_reports.sort_values().plot(kind="barh")
plt.title("Top 10 reported side effects (Q3 2026)")
plt.xlabel("Number of reports")
plt.ylabel("Side effect")
plt.tight_layout()
plt.show()