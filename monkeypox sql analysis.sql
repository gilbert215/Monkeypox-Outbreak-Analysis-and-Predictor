create database mpox;
use mpox;
show table status;
select * from monkeypox;

drop table rest_world;

create table global(
SELECT * FROM monkeypox
WHERE location = 'World');

select * from global;

create table rest_world(
select * from monkeypox 
where location != 'World');
show table status;

select * from rest_world;

/* countries with mpox cases globally*/

select count(distinct location) as number_of_countries_with_mpox_cases_globally
from monkeypox;

/* daily global average new cases*/

select avg( new_cases) as average_daily_new_cases
from global;

/* daily global average death cases*/

select avg( new_deaths) as average_daily_death_cases
from global;

/* total cases globally */

select sum( total_cases) as total_global_cases
from global;

/* total death globally */

select sum( total_deaths) as total_death_globally
from global;

/* timeframe of our analysis */

select count(distinct date) as timeframe
from monkeypox;


/* top 5 countries with most cases */

SELECT location, SUM(new_cases) AS total_new_cases
FROM rest_world
GROUP BY location
ORDER BY total_new_cases DESC
LIMIT 5;

/* months where most cases appeared */

SELECT 
    YEAR(date) AS year, 
    MONTH(date) AS month, 
    SUM(new_cases) AS total_new_cases
FROM rest_world
GROUP BY YEAR(date), MONTH(date)
ORDER BY total_new_cases DESC
LIMIT 5;

/* top 5 countries with less cases */
SELECT location, SUM(new_cases) AS total_new_cases
FROM rest_world
GROUP BY location
ORDER BY total_new_cases ASC
LIMIT 5;

