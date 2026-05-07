CREATE DATABASE world_HR;

USE world_HR;

CREATE TABLE dim_regions (
	region_id INT PRIMARY KEY,
    region_name VARCHAR(100) NOT NULL);

CREATE TABLE dim_countries (
	country_id INT PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL,
    region_id INT,
    population BIGINT,
    area_km2 FLOAT,
    CONSTRAINT fk_countries_regions FOREIGN KEY (region_id) REFERENCES dim_regions(region_id));
    
CREATE TABLE fact_happiness (
	country_id INT PRIMARY KEY,
    happiness_score FLOAT NOT NULL,
    gdp_per_capita FLOAT,
    life_expectancy FLOAT,
    freedom FLOAT,
    corruption FLOAT,
    CONSTRAINT fk_happiness_countries FOREIGN KEY (country_id) REFERENCES dim_countries(country_id));
	
	
    

    
	
    

    
