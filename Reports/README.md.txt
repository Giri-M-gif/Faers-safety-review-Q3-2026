FDA adverse event safety review (FAERS, Q3 2026)

An end-to-end analytics project on real drug safety data: cleaned in Python, stored and queried in MySQL, and presented in a Power BI dashboard.

Question

Who is reporting adverse drug events, which drugs and side effects appear most often, and how serious are the reports?

Data

Source:  FDA Adverse Event Reporting System (FAERS), quarterly ASCII files for Q3 2026
Tables used: DEMO (patient and report details), DRUG (drugs taken), REAC (side effects), OUTC (serious outcomes)
Scale: [FILL: total reports after cleaning] reports and about 1.36 million reaction records
Not included in this report:  the raw data files (too large for GitHub). Download them from the FDA FAERS page and place them in `Data/raw/`.

Method

1. Explore  - Python (pandas), inspected each table, checked missing values and structure 
2. Clean - Python (pandas), kept only the latest version of each case, converted age to years, standardized sex, flagged impossible ages as missing, kept unknown values labelled instead of deleting them 
3. Load - Python (SQL Alchemy) to MySQL, loaded clean tables with explicit column types 
4. Analyse - SQL , Joins, grouping, and indexes; staging tables for primary suspect drugs and serious cases |
5. Visualize | Power BI | One-page dashboard with KPI cards, demographics, side effects, and a drug filter |

Key findings

1. Report volume: 421403 reports. Tirzepatide and semaglutide have the most reports as the primary suspect drug.
2. Seriousness: 220002 or 52.2% of reports record at least one serious outcome. Cancer drugs and immunosuppressants (for example carboplatin, bevacizumab, pembrolizumab, mycophenolate, infliximab) have the highest serious shares.
3. Side effects: After separating usage issues (such as "Off label use" and "Drug ineffective") from clinical events, the most reported clinical events include pruritus, rash, vomiting, and pyrexia.
4. Data gaps: 18.1%  of reports have no recorded sex and 36% have no recorded age, which limits demographic comparisons.

 Interpretation

1. GLP-1 drugs lead the report counts, tirzepatide and semaglutide are very widely used, and newer, high-profile drugs tend to attract more reporting. High report counts reflect usage and attention as well as safety. Vomiting appearing among the top clinical events is consistent with the known gastrointestinal effects of this drug class.
2. A high serious share does not mean a drug is more dangerous, oncology and immunosuppressant drugs are given to very ill patients, so the reports tend to involve serious outcomes whatever the drug's own risk. Comparing drugs fairly would need exposure data.
3. Clozapine ranks near the top for serious share, this fits its profile: it is a drug with well-known serious adverse effects that require monitoring, and reports are likely to flag those.
4. Generic terms are not safety signals, terms like "Off label use", "Drug ineffective", and "Product dose omission issue" describe how a product was used, not a body reaction, so the dashboard separates them from clinical events.

Limitations

1. Reports describe suspected, not proven, drug effects.
- There is no count of patients exposed, so report counts cannot be turned into risk or incidence.
- Reporting is voluntary and varies with drug popularity and media attention.
- Drug names are free text; the active ingredient field was used to reduce inconsistency, but some errors remain.
- A single quarter of data was analysed, so patterns may not be stable over time.

Recommendations

1. Repeat the analysis across several quarters to check whether the patterns are stable.
2. Add prescription volume data so reporting rates can be calculated.
3. Have a clinical safety team review the most reported clinical events for the highest-volume drugs.


