USE faers_db;

-- Reports by sex, with percentage
SELECT sex, COUNT(*) AS reports,
       ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM demo), 1) AS pct
FROM demo
GROUP BY sex
ORDER BY reports DESC;

-- Reports by age group
SELECT
    CASE
        WHEN age_years IS NULL THEN 'Unknown'
        WHEN age_years < 18 THEN '0-17'
        WHEN age_years < 45 THEN '18-44'
        WHEN age_years < 65 THEN '45-64'
        WHEN age_years < 75 THEN '65-74'
        ELSE '75+'
    END AS age_group,
    COUNT(*) AS reports
FROM demo
GROUP BY age_group
ORDER BY reports DESC;

-- Top 10 reporting countries
SELECT occr_country, COUNT(*) AS reports
FROM demo
GROUP BY occr_country
ORDER BY reports DESC
LIMIT 10;

-- Top 10 side effects by number of reports
SELECT pt AS side_effect, COUNT(DISTINCT primaryid) AS reports
FROM reac
GROUP BY pt
ORDER BY reports DESC
LIMIT 10;

-- Top 15 primary suspect drugs
SELECT prod_ai AS drug, COUNT(*) AS reports
FROM ps_drug
GROUP BY prod_ai
ORDER BY reports DESC
LIMIT 15;

-- Serious share by drug (drugs with at least 500 reports)
SELECT
    p.prod_ai AS drug,
    COUNT(*) AS reports,
    COUNT(s.primaryid) AS serious_reports,
    ROUND(100 * COUNT(s.primaryid) / COUNT(*), 1) AS pct_serious
FROM ps_drug AS p
LEFT JOIN serious_case AS s ON p.primaryid = s.primaryid
GROUP BY p.prod_ai
HAVING COUNT(*) >= 500
ORDER BY pct_serious DESC
LIMIT 20;