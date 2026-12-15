-- Crop yield queries

-- 1. Average yield, production and yield gap by zone
SELECT p.zone,
       COUNT(*)                                            AS plots,
       ROUND(AVG(p.yield_t_ha), 2)                         AS avg_yield_t_ha,
       ROUND(SUM(p.yield_t_ha * p.area_ha), 0)             AS production_t,
       z.potential_t_ha,
       ROUND(100.0 * (z.potential_t_ha - AVG(p.yield_t_ha)) / z.potential_t_ha, 0) AS yield_gap_pct
FROM plots p
JOIN zones z ON z.zone = p.zone
GROUP BY p.zone, z.potential_t_ha
ORDER BY yield_gap_pct DESC;

-- 2. Yield by year and zone with change vs previous year
WITH y AS (
    SELECT zone, year, AVG(yield_t_ha) AS avg_yield FROM plots GROUP BY zone, year
)
SELECT zone, year, ROUND(avg_yield, 2) AS avg_yield,
       ROUND(avg_yield - LAG(avg_yield) OVER (PARTITION BY zone ORDER BY year), 2) AS change_vs_prev_year
FROM y
ORDER BY zone, year;

-- 3. Improved seed and fertiliser bands
SELECT CASE WHEN improved_seed = 1 THEN 'Improved seed' ELSE 'Local seed' END AS seed,
       CASE WHEN fertiliser_kg_ha = 0 THEN '0 none'
            WHEN fertiliser_kg_ha < 50 THEN '1 under 50'
            WHEN fertiliser_kg_ha < 100 THEN '2 50-99'
            ELSE '3 100+' END AS fertiliser_band,
       COUNT(*) AS plots,
       ROUND(AVG(yield_t_ha), 2) AS avg_yield_t_ha
FROM plots
GROUP BY seed, fertiliser_band
ORDER BY seed, fertiliser_band;

-- 4. Impact of fall armyworm by zone
SELECT zone,
       ROUND(AVG(CASE WHEN fall_armyworm = 0 THEN yield_t_ha END), 2) AS yield_no_attack,
       ROUND(AVG(CASE WHEN fall_armyworm = 1 THEN yield_t_ha END), 2) AS yield_with_attack,
       ROUND(100.0 * AVG(fall_armyworm), 1)                            AS plots_attacked_pct
FROM plots
GROUP BY zone;

-- 5. Top 10% best plots per zone: what do they do differently?
WITH ranked AS (
    SELECT *, NTILE(10) OVER (PARTITION BY zone ORDER BY yield_t_ha DESC) AS decile FROM plots
)
SELECT zone,
       CASE WHEN decile = 1 THEN 'Top 10%' ELSE 'Others' END AS grp,
       ROUND(AVG(fertiliser_kg_ha))          AS avg_fertiliser,
       ROUND(100.0 * AVG(improved_seed), 0)  AS improved_seed_pct,
       ROUND(AVG(planting_delay_days), 1)    AS avg_planting_delay,
       ROUND(AVG(extension_visits), 1)       AS avg_extension_visits
FROM ranked
GROUP BY zone, grp
ORDER BY zone, grp DESC;
