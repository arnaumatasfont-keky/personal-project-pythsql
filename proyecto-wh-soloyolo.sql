USE world_hr;

WITH top5ranking AS (
SELECT
country_name,
region_name,
happiness_score,
RANK () OVER (PARTITION by region_name ORDER BY happiness_score DESC) as position
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dr.region_id = dc.region_id)
SELECT *
FROM top5ranking
WHERE position <= 5;

(SELECT
country_name,
region_name,
(population / area_km2) as densitat_pobl,
corruption
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dr.region_id = dc.region_id
ORDER BY densitat_pobl DESC LIMIT 3)
UNION ALL 
(SELECT
country_name,
region_name,
(population / area_km2) as densitat_pobl,
corruption
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dr.region_id = dc.region_id
ORDER BY densitat_pobl ASC LIMIT 3);

(SELECT
country_name,
region_name,
population,
corruption
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dr.region_id = dc.region_id
ORDER BY population DESC LIMIT 3)
UNION ALL 
(SELECT
country_name,
region_name,
population,
corruption
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dr.region_id = dc.region_id
ORDER BY population ASC LIMIT 3);

SELECT
dr.region_name,
ROUND(AVG(fh.happiness_score), 2) AS average_happiness,
COUNT(dc.country_id) AS num_countries
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dc.region_id = dr.region_id
GROUP BY dr.region_id 
ORDER BY average_happiness DESC;

SELECT
dr.region_name,
ROUND(AVG(fh.corruption), 2) AS average_corruption,
COUNT(dc.country_id) AS num_countries
FROM fact_happiness fh
	JOIN dim_countries dc ON fh.country_id = dc.country_id
    JOIN dim_regions dr ON dc.region_id = dr.region_id
GROUP BY dr.region_id 
ORDER BY average_corruption DESC;