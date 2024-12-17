SELECT o.ship FROM Outcomes o
JOIN Classes c ON c.class = o.ship
UNION
SELECT name FROM Ships s
WHERE s.name = s.class
