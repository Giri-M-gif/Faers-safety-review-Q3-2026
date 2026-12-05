USE faers_db;

-- Primary suspect drugs: one row per report and active ingredient
CREATE TABLE ps_drug AS
SELECT DISTINCT primaryid, prod_ai
FROM drug
WHERE role_cod = 'PS'
  AND prod_ai IS NOT NULL;

CREATE INDEX idx_ps_primaryid ON ps_drug (primaryid);
CREATE INDEX idx_ps_ai ON ps_drug (prod_ai);

-- Reports with at least one serious outcome
CREATE TABLE serious_case AS
SELECT DISTINCT primaryid FROM outc;

ALTER TABLE serious_case ADD PRIMARY KEY (primaryid);

-- Reports that have a primary suspect drug
CREATE TABLE report_pop AS
SELECT DISTINCT primaryid FROM ps_drug;

ALTER TABLE report_pop ADD PRIMARY KEY (primaryid);

-- Reactions limited to those reports, one row per report and side effect
CREATE TABLE reac_pop AS
SELECT DISTINCT r.primaryid, r.pt
FROM reac AS r
JOIN report_pop AS p ON r.primaryid = p.primaryid;

CREATE INDEX idx_rp_primaryid ON reac_pop (primaryid);
CREATE INDEX idx_rp_pt ON reac_pop (pt);

-- Total reports per side effect across all drugs
CREATE TABLE pt_totals AS
SELECT pt, COUNT(*) AS total_r
FROM reac_pop
GROUP BY pt;

CREATE INDEX idx_ptt_pt ON pt_totals (pt);