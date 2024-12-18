SELECT prod.model, PC.price FROM Product prod
INNER JOIN PC ON PC.model = prod.model
WHERE prod.maker = 'B'
UNION
SELECT prod.model, l.price FROM Product prod
INNER JOIN Laptop l ON l.model = prod.model
WHERE prod.maker = 'B'