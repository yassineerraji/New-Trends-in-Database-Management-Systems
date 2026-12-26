-- Our worked example (notes/worked_example.md), 200 times larger.
-- Directors born in Paris make only French movies. Everything else is uniform.
-- Rows are stored in shuffled order, so no join order gets a head start from it.

-- 20,000 directors, 400 per birth city. The first 400 were born in Paris.
CREATE OR REPLACE TABLE director AS
SELECT id,
       CASE WHEN id < 400 THEN 'Paris' ELSE 'city_' || (id // 400) END AS birth_city
FROM range(20000) t(id)
ORDER BY hash(id);

-- 200,000 movies. Each director makes 10 of them, one in each of 10 rounds.
-- Directors born in Paris make only French movies. That is the one correlation.
-- The other directors share 600 French movies per round, so 5% of all movies are French.
-- The rest go to 19 other countries, 1,000 per round each. The slot moves on
-- every round, so each director's movies land in different countries.

CREATE OR REPLACE TABLE movie AS
WITH m AS (
  SELECT id, id % 20000 AS director_id, id // 20000 AS round
  FROM range(200000) t(id)
), p AS (
  SELECT *, (director_id - 400 + 1000 * round) % 19600 AS slot
  FROM m
)
SELECT id, director_id,
       CASE WHEN director_id < 400 THEN 'France'
            WHEN slot < 600        THEN 'France'
            ELSE 'country_' || (1 + (slot - 600) // 1000)
       END AS country
FROM p
ORDER BY hash(id);

-- 500 keywords. Keyword 0 is 'murder'.
CREATE OR REPLACE TABLE keyword AS
SELECT id, CASE WHEN id = 0 THEN 'murder' ELSE 'keyword_' || id END AS keyword
FROM range(500) t(id)
ORDER BY hash(id);

-- 50 keywords per movie, 10 million rows. A movie of round r gets keywords 50r to 50r + 49.
-- So 'murder' tags the round-0 movies, 10% of all movies, in every country and for every director.
CREATE OR REPLACE TABLE movie_keyword AS
SELECT m.id AS movie_id, 50 * (m.id // 20000) + j AS keyword_id
FROM movie m, range(50) t(j)
ORDER BY hash(m.id, j);
