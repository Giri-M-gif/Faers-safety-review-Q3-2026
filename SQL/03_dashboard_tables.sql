USE faers_db;

-- One row per report, with readable labels for the dashboard
CREATE TABLE dash_report AS
SELECT
    d.primaryid,
    CASE d.sex WHEN 'M' THEN 'Male' WHEN 'F' THEN 'Female' ELSE 'Unknown' END AS sex,
    CASE
        WHEN d.age_years IS NULL THEN 'Unknown'
        WHEN d.age_years < 18 THEN '0-17'
        WHEN d.age_years < 45 THEN '18-44'
        WHEN d.age_years < 65 THEN '45-64'
        WHEN d.age_years < 75 THEN '65-74'
        ELSE '75+'
    END AS age_group,
    COALESCE(d.occr_country, 'Unknown') AS country,
    CASE WHEN s.primaryid IS NOT NULL THEN 'Serious' ELSE 'Not serious recorded' END AS seriousness
FROM demo AS d
LEFT JOIN serious_case AS s ON d.primaryid = s.primaryid;

-- Sort order for age groups in Power BI
ALTER TABLE dash_report ADD COLUMN age_order TINYINT;
SET SQL_SAFE_UPDATES = 0;
UPDATE dash_report
SET age_order = CASE age_group
    WHEN '0-17'  THEN 1
    WHEN '18-44' THEN 2
    WHEN '45-64' THEN 3
    WHEN '65-74' THEN 4
    WHEN '75+'   THEN 5
    ELSE 6
END;

-- Top 50 side effects, labeled by type
CREATE TABLE dash_top_reactions AS
SELECT
    pt AS side_effect,
    COUNT(*) AS reports,
    CASE
        WHEN pt IN ('Off label use', 'Drug ineffective', 'Product dose omission issue',
                    'Product use issue', 'Incorrect dose administered',
                    'Therapeutic product effect decreased',
                    'Therapy interrupted', 'Wrong technique in product usage process')
            THEN 'Use / effectiveness issue'
        WHEN pt = 'Death' THEN 'Outcome term'
        ELSE 'Clinical event'
    END AS term_type
FROM reac_pop
GROUP BY pt
ORDER BY reports DESC
LIMIT 50;

-- Top 50 primary suspect drugs with serious share
CREATE TABLE dash_top_drugs AS
SELECT
    p.prod_ai AS drug,
    COUNT(*) AS reports,
    COUNT(s.primaryid) AS serious_reports,
    ROUND(100 * COUNT(s.primaryid) / COUNT(*), 1) AS pct_serious
FROM ps_drug AS p
LEFT JOIN serious_case AS s ON p.primaryid = s.primaryid
GROUP BY p.prod_ai
HAVING COUNT(*) >= 500
ORDER BY reports DESC
LIMIT 50;

-- Side effects of each top drug
CREATE TABLE dash_drug_reaction AS
SELECT
    p.prod_ai AS drug,
    rp.pt AS side_effect,
    COUNT(*) AS reports
FROM ps_drug AS p
JOIN dash_top_drugs AS t ON p.prod_ai = t.drug
JOIN reac_pop AS rp ON p.primaryid = rp.primaryid
GROUP BY p.prod_ai, rp.pt
HAVING COUNT(*) >= 10;