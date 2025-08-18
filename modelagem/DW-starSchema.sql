fact_id SERIAL PRIMARY KEY,
date_key INT NOT NULL,          -- FK para DimTempo
serie_key INT NOT NULL,         -- FK para DimSerie
rank INT,
weeks_in_top INT,
popularity NUMERIC,
vote_average NUMERIC,
vote_count NUMERIC

serie_key SERIAL PRIMARY KEY,
id_api INT,                      -- id original da API
title TEXT,
original_name TEXT,
original_language TEXT,
first_air_date DATE

genre_key SERIAL PRIMARY KEY,
genre_id INT,
genre_name TEXT


country_key SERIAL PRIMARY KEY,
country_code TEXT,
country_name TEXT

date_key INT PRIMARY KEY,       -- formato AAAAMMDD
date DATE,
year INT,
month INT,
week INT,
weekday_name TEXT

                dim_date
                   |
                   |
dim_genre --- bridge_serie_genre --- dim_serie --- fact_top10 --- dim_country


SELECT g.genre_name, SUM(f.popularity) AS total_popularity
FROM fact_top10 f
JOIN dim_serie s ON f.serie_key = s.serie_key
JOIN bridge_serie_genre b ON s.serie_key = b.serie_key
JOIN dim_genre g ON b.genre_key = g.genre_key
JOIN dim_date d ON f.date_key = d.date_key
WHERE d.month = 8 AND d.year = 2025
GROUP BY g.genre_name
ORDER BY total_popularity DESC
LIMIT 5;
