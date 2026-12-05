USE faers_db;

-- Checks that the dashboard numbers match the database
SELECT COUNT(*) AS total,
       SUM(seriousness = 'Serious') AS serious,
       ROUND(100 * SUM(seriousness = 'Serious') / COUNT(*), 1) AS pct_serious,
       ROUND(100 * SUM(sex = 'Unknown') / COUNT(*), 1) AS pct_sex_unknown,
       ROUND(100 * SUM(age_group = 'Unknown') / COUNT(*), 1) AS pct_age_unknown
FROM dash_report;