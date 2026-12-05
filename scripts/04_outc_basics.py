from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
path = BASE / "Data" / "raw" / "OUTC26Q3.txt"

outc = pd.read_csv(path, sep="$", dtype=str, encoding="latin-1", low_memory=False)

# --- Block 1: first look ---
print(outc.shape)
print(outc.columns.tolist())
print(outc.head())
print(outc.isna().sum())

# --- Block 2: outcome counts ---
print("Outcome rows:", len(outc))
print("Unique reports with a serious outcome:", outc["primaryid"].nunique())

by_outcome = outc.groupby("outc_cod")["primaryid"].nunique().sort_values(ascending=False)
print(by_outcome)

# --- Block 3: readable names ---
names = {
    "DE": "Death",
    "LT": "Life-threatening",
    "HO": "Hospitalization",
    "DS": "Disability",
    "CA": "Congenital anomaly",
    "RI": "Required intervention",
    "OT": "Other serious",
}

by_outcome.index = by_outcome.index.map(names)
print(by_outcome)

# --- Block 4: serious share ---
demo_path = BASE / "Data" / "raw" / "DEMO26Q3.txt"
demo = pd.read_csv(demo_path, sep="$", dtype=str, encoding="latin-1",
                   usecols=["primaryid"], low_memory=False)

total_reports = demo["primaryid"].nunique()
serious_reports = outc["primaryid"].nunique()

print("All reports:", total_reports)
print("Reports with a serious outcome:", serious_reports)
print("Serious share (%):", round(serious_reports / total_reports * 100, 1))

# --- Block 5: chart ---
import matplotlib.pyplot as plt

by_outcome.sort_values().plot(kind="barh")
plt.title("Serious outcomes by number of reports (Q3 2026)")
plt.xlabel("Number of reports")
plt.ylabel("Outcome")
plt.tight_layout()
plt.show()