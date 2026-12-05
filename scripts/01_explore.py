
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent

path = BASE / "Data" / "raw" / "DEMO26Q3.txt"

demo = pd.read_csv(path, sep="$", dtype=str, encoding="latin-1", low_memory=False)

print(demo.shape)               # (rows, columns)
print(demo.columns.tolist())    # all column names
print(demo.head())              # first 5 rows
print(demo.isna().sum())        # missing values per column
print("Total rows:",len(demo))
print("unique primaryid:",demo["primaryid"].nunique())
print("unique caseid:",demo["caseid"].nunique())

#report split by sex
print(demo["sex"].value_counts(dropna=False))

#report split by age
print(demo["age_cod"].value_counts(dropna=False))
demo["age_num"]=pd.to_numeric(demo["age"],errors="coerce")
age_years=demo[demo["age_cod"]=="Y"]["age_num"]
print(age_years.describe())

# --- country ---
print(demo["occr_country"].value_counts().head(10))

