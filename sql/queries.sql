-- Q1: Count by city
SELECT city, COUNT(*) AS business_count
FROM businesses
GROUP BY city
ORDER BY city;

-- Q2: Count by industry
SELECT industry, COUNT(*) AS business_count
FROM businesses
GROUP BY industry
ORDER BY industry;

-- Q3: Missing website
SELECT COUNT(*) AS missing_website_count
FROM businesses
WHERE website IS NULL;

-- Q4: Count by source
SELECT source, COUNT(*) AS observation_count
FROM source_observations
GROUP BY source;

-- Q5: Join business to observation
SELECT b.business_id, b.name, b.city, b.industry, o.source, o.observed_at
FROM businesses b
JOIN source_observations o ON b.business_id = o.business_id
ORDER BY b.business_id;