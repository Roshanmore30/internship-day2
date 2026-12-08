-- schema.sql
DROP TABLE IF EXISTS source_observations;
DROP TABLE IF EXISTS businesses;

CREATE TABLE businesses (
    business_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    industry VARCHAR(50) NOT NULL,
    website VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE source_observations (
    observation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    business_id INT NOT NULL,
    source VARCHAR(50) NOT NULL,
    observed_at DATE NOT NULL,
    notes TEXT,
    FOREIGN KEY (business_id) REFERENCES businesses(business_id)
);

CREATE INDEX idx_businesses_city ON businesses(city);
CREATE INDEX idx_businesses_industry ON businesses(industry);
CREATE INDEX idx_obs_business ON source_observations(business_id);