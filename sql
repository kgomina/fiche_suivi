CREATE TABLE personnel (
id SERIAL PRIMARY KEY,
nom VARCHAR(100),
prenoms VARCHAR(150),
poste VARCHAR(150),
service VARCHAR(150),
date_affectation DATE,
diplomes TEXT,
date_saisie TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
