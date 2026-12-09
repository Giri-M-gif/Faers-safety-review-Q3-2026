FDA Adverse Event Safety Review: FAERS Q3 2026

![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-SQL-4479A1?logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)

📌Project Overview

This project is an end-to-end analysis of real-world adverse drug event reports from the FDA Adverse Event Reporting System (FAERS) for the third quarter of 2026. It covers 421403 reports reports and about 1.36 million reported reactions.

The goal is to show how public, spontaneous reporting data can be taken from raw text files to a decision-ready dashboard: which drugs and side effects are reported most often, how serious the reports are, and who is reporting.

Each stage uses the tool best suited to it: Python for cleaning, MySQL for storage and analysis, and Power BI for presentation.

📝Workflow: Raw FAERS files → Exploration (Python) → Cleaning and deduplication (Python) → Loading into MySQL → SQL analysis and staging tables → Power BI dashboard → Written summary

💡Important: This project is for educational and portfolio purposes. Report counts reflect reporting patterns, not incidence, risk, or proven causation. See Limitations.

🎯Objectives

1.Understand the structure of the FAERS tables and how they link through a shared report ID
2.Clean the data without silently losing records
3.Identify the most frequently reported drugs and side effects
4.Measure the share of reports with a serious outcome, overall and by drug
5.Separate genuine clinical events from usage issues such as off-label use
6.Present the results in a dashboard that a non-technical reader can use

🪎Data 

| Item | Detail |
|---|---|
| Source | FDA Adverse Event Reporting System (FAERS) |
| Period | Q3 2026 (quarterly release) |
| Format | ASCII text files, columns separated by `$` |
| Size | 421403 reports after deduplication; 1,362,203 reaction records across 421,405 reports in the reaction file |
| Access | Public, free download from the FDA FAERS page |
| Raw files in this repo? | No. They are too large for GitHub (the drug file alone is about 140 MB). Download them and place them in `Data/raw/` |

📂Files used

| File | Contents | Columns used | Approx. size | Used? |
|---|---|---|---|---|
| `DEMO26Q3.txt` | Report and patient details | `primaryid`, `caseid`, `caseversion`, `age`, `age_cod`, `sex`, `occr_country`, `event_dt` | 58 MB | Yes |
| `DRUG26Q3.txt` | Drugs taken in each report | `primaryid`, `drug_seq`, `role_cod`, `drugname`, `prod_ai` | 140 MB | Yes |
| `REAC26Q3.txt` | Reported side effects (MedDRA preferred terms) | `primaryid`, `pt` | 50 MB | Yes |
| `OUTC26Q3.txt` | Serious outcomes (death, hospitalization, and others) | `primaryid`, `outc_cod` | 6 MB | Yes |
| `INDI26Q3.txt` | Reason the drug was prescribed | n/a | 50 MB | No |
| `THER26Q3.txt` | Therapy start and end dates | n/a | 12 MB | No |
| `RPSR26Q3.txt` | Report sources | n/a | under 1 MB | No |

All tables link through `primaryid`, the unique ID of each report.
-Source - FDA FAERS Public Dashboard
-Tables used - 	DEMO (report and patient details), DRUG (drugs taken), REAC (reactions), OUTC (serious outcomes)
-Scale - 421403 reports after deduplication; 1,362,203 reaction records across 421,403 reports in the reaction file
🔬Methodology

1. Exploration (Python, pandas)

Each table was loaded and inspected for size, columns, and missing values. Key findings at this stage: a report can have several reactions and several drugs, and the same case can appear in multiple versions.

2. Cleaning (Python, pandas)

-Kept only the latest version of each case so no case is counted twice
-Converted age to years from mixed units (years, months, days, decades) and set impossible ages (outside 0 to 120) to missing
-Standardized sex to Male, Female, or Unknown
-Kept missing values and labeled them as Unknown instead of deleting rows
-Filtered all tables to the same set of surviving report IDs so they stay consistent

4. Loading (Python to MySQL)

Clean tables were written to MySQL with explicit column types and indexes to keep joins fast.

4. Analysis (SQL)

-Built compact staging tables for primary suspect drugs and serious cases, since the full drug table has millions of rows
-Used joins, grouping, and COUNT(DISTINCT ...) so each report is counted once per drug or reaction
-Calculated the serious share per drug with a minimum report count to avoid unreliable percentages from tiny groups
-Saved results as dashboard-ready summary tables

6. Dashboard (Power BI)

A one-page dashboard with KPI cards, demographic charts, top clinical events, top drugs, serious share by drug, and a drug filter. Usage issues are tagged separately so they do not appear as safety findings.

🏅Key Findings

-Volume:  421403 reports. Tirzepatide and semaglutide have the most reports as the primary suspect drug.
-Seriousness: 220002 or 52.2%  of reports record a serious outcome. The highest shares are for cancer drugs and immunosuppressants.
-Side effects: The most reported clinical events include pruritus, rash, vomiting, and pyrexia, once usage issues are separated out.
-Data gaps: 18.1% of reports have no recorded sex and 36% have no recorded age.

🔗Interpretation

-GLP-1 drugs lead the counts because they are widely used and heavily discussed. High report counts reflect usage and attention as well as safety. Vomiting among   the top clinical events fits the known gastrointestinal effects of this class.
-A high serious share does not mean a drug is more dangerous. Oncology and immunosuppressant drugs are given to very ill patients, so their reports tend to be serious whatever the drug's own risk.
-Generic terms are not safety signals. Terms such as "Off label use" and "Drug ineffective" describe how a product was used, not a body reaction.

🚩Limitations

-Reports describe suspected, not proven, drug effects
-There is no count of patients exposed, so counts cannot become risk or incidence
-Reporting is voluntary and varies with drug popularity and media attention
-Drug names are free text; the active ingredient field reduces but does not remove inconsistency
-Only one quarter was analyzed, so patterns may change over time

💀Repository Structure

faers-safety-review/
    README.md
    requirements.txt
    .gitignore
    images/
        dashboard.png
    scripts/
        01_explore_demo.py
        02_explore_reac.py
        03_explore_drug.py
        04_explore_outc.py
        05_merge_analysis.py
        06_clean_data.py
        07_load_to_mysql.py
    sql/
        01_helper_tables.sql
        02_analysis_queries.sql
        03_dashboard_tables.sql
        04_verification.sql
    powerbi/
        faers_dashboard.pbix
    reports/
        FDA-Adverse-Event-Analysis-Q3-2026.pdf

🧬How to Reproduce

-Download the FAERS Q3 2026 ASCII files and place them in Data/raw/
-Install the packages: pip install -r requirements.txt
-Run the scripts in scripts/ in numbered order, adding your own MySQL credentials locally (never commit them)
-Run the files in sql/ in numbered order in MySQL Workbench
-Open powerbi/faers_dashboard.pbix and point it at your local faers_db database

⚙️Tools

Python (pandas, SQLAlchemy), MySQL, SQL, Power BI, DAX
