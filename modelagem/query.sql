CREATE TABLE stag_topsemanal (
    id INT PRIMARY KEY,
    title TEXT,
    rank NUMERIC,
    weekly_in_top INT,
    inserted_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE stag_infonetflix (
    id INT PRIMARY KEY,
    id_top_serie INT,
    name TEXT,
    original_name TEXT,
    original_language TEXT,
    first_air_date DATE,
    genre_ids VARCHAR,
    popularity NUMERIC,
    vote_average NUMERIC,
    vote_count NUMERIC,
    origin_country TEXT,
    inserted_at TIMESTAMP DEFAULT NOW(),
    CONSTRAINT fk_topserie FOREIGN KEY (id_top_serie) REFERENCES stag_topsemanal(id)
);

----------------------------------------------------------------------------------------

INSERT INTO stag_topsemanal(id,title,rank,weekly_in_top) VALUES (1,'Teste',1,1);

INSERT INTO stag_infonetflix (
    id, id_top_serie, name, original_name, original_language, first_air_date,
    genre_ids, popularity, vote_average, vote_count, origin_country
) VALUES
    (101, 1, 'TESTE', 'Teste', 'te', '2022-08-05',
     '[10765,18,10759]', 39.37, 7.9, 2331, '["te"]'),

---------------------------------------------------------------------------------------

select * from stag_infonetflix si ;

select * from stag_topsemanal st ;

---------------------------------------------------------------------------------------