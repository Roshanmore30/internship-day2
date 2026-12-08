INSERT INTO businesses (name, city, industry, website) VALUES
-- 10 Businesses in Pune
('Pune Tech 1', 'Pune', 'IT Services', 'https://example.com'),
('Pune Tech 2', 'Pune', 'IT Services', 'https://example.com'),
('Pune Fin 1', 'Pune', 'Finance', 'https://example.com'),
('Pune Fin 2', 'Pune', 'Finance', 'https://example.com'),
('Pune Health 1', 'Pune', 'Healthcare', 'https://example.com'),
('Pune Retail 1', 'Pune', 'Retail', 'https://example.com'),
('Pune Edu 1', 'Pune', 'Education', 'https://example.com'),
('Pune Mfg 1', 'Pune', 'Manufacturing', 'https://example.com'),
('Pune Tech 3', 'Pune', 'IT Services', 'https://example.com'),
('Pune Retail 2', 'Pune', 'Retail', NULL),
-- 20 Businesses across other cities (same 6 industries)
('Mumbai Fin 1', 'Mumbai', 'Finance', 'https://example.com'),
('Mumbai Fin 2', 'Mumbai', 'Finance', 'https://example.com'),
('Mumbai Tech 1', 'Mumbai', 'IT Services', 'https://example.com'),
('Mumbai Retail 1', 'Mumbai', 'Retail', 'https://example.com'),
('Mumbai Health 1', 'Mumbai', 'Healthcare', 'https://example.com'),
('Bengaluru Tech 1', 'Bengaluru', 'IT Services', 'https://example.com'),
('Bengaluru Tech 2', 'Bengaluru', 'IT Services', 'https://example.com'),
('Bengaluru Edu 1', 'Bengaluru', 'Education', 'https://example.com'),
('Bengaluru Fin 1', 'Bengaluru', 'Finance', 'https://example.com'),
('Bengaluru Health 1', 'Bengaluru', 'Healthcare', 'https://example.com'),
('Delhi Retail 1', 'Delhi', 'Retail', 'https://example.com'),
('Delhi Retail 2', 'Delhi', 'Retail', 'https://example.com'),
('Delhi Edu 1', 'Delhi', 'Education', 'https://example.com'),
('Delhi Mfg 1', 'Delhi', 'Manufacturing', 'https://example.com'),
('Delhi Fin 1', 'Delhi', 'Finance', 'https://example.com'),
('Chennai Mfg 1', 'Chennai', 'Manufacturing', 'https://example.com'),
('Chennai Mfg 2', 'Chennai', 'Manufacturing', 'https://example.com'),
('Chennai Health 1', 'Chennai', 'Healthcare', 'https://example.com'),
('Chennai Edu 1', 'Chennai', 'Education', 'https://example.com'),
('Chennai Tech 1', 'Chennai', 'IT Services', 'https://example.com');

-- Insert 1 observation per business (30 total)
INSERT INTO source_observations (business_id, source, observed_at)
SELECT business_id,
       CASE WHEN business_id % 2 = 0 THEN 'Google Maps' ELSE 'LinkedIn' END,
       '2026-12-08'
FROM businesses;