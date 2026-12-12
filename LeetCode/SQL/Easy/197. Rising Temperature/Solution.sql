# Write your MySQL query statement below
select w.id as Id
from Weather w
join Weather e
on datediff(w.recordDate,e.recordDate) = 1
where w.temperature > e.temperature
order by id;