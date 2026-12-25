-- Our worked example (notes/worked_example.md), scaled up s times.
-- Every count of the example is multiplied by s. The rows are stored in a
-- shuffled order, so that no plan profits from the order we generate them in.

SET VARIABLE s = 200;

-- 100·s directors. 50 birth cities with 2·s directors each. City 0 is Paris.
CREATE OR REPLACE TABLE director AS
SELECT id,
       CASE WHEN id < 2 * getvariable('s') THEN 'Paris'
            ELSE 'city_' || (id // (2 * getvariable('s'))) END AS birth_city
FROM range(100 * getvariable('s')) t(id)
ORDER BY hash(id);

-- 1000·s movies. Movie m is made by director m mod 100·s, in "round"
-- r = m // 100·s (0 to 9), so each director makes 10 movies, one per round.
-- The one correlation: every movie of a Paris-born director is French.
-- The other directors make 3·s French movies per round, so that 5% of all
-- movies are French. The other 19 countries get 5·s movies per round each.
CREATE OR REPLACE TABLE movie AS
WITH m AS (
  SELECT id,
         id %  (100 * getvariable('s')) AS director_id,
         id // (100 * getvariable('s')) AS round
  FROM range(1000 * getvariable('s')) t(id)
), p AS (
  SELECT *,
         (director_id - 2 * getvariable('s') + 5 * getvariable('s') * round)
           % (98 * getvariable('s')) AS slot
  FROM m
)
SELECT id, director_id,
       CASE WHEN director_id < 2 * getvariable('s') THEN 'France'
            WHEN slot < 3 * getvariable('s')        THEN 'France'
            ELSE 'country_' || (1 + (slot - 3 * getvariable('s')) // (5 * getvariable('s')))
       END AS country,
       round
FROM p
ORDER BY hash(id);

-- 500 keywords in 10 groups of 50. Keyword 0 is 'murder'.
CREATE OR REPLACE TABLE keyword AS
SELECT id,
       CASE WHEN id = 0 THEN 'murder' ELSE 'keyword_' || id END AS keyword
FROM range(500) t(id)
ORDER BY hash(id);

-- 50 keywords per movie: a movie of round r gets the 50 keywords of group r.
-- So 'murder' is on the round-0 movies: 10% of the movies, in every country
-- and for every director, independent of the rest.
CREATE OR REPLACE TABLE movie_keyword AS
SELECT m.id AS movie_id, 50 * m.round + j AS keyword_id
FROM movie m, range(50) t(j)
ORDER BY hash(m.id, j);

ALTER TABLE movie DROP COLUMN round;
