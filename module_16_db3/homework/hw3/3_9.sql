SELECT DISTINCT pr.maker FROM Product pr
INNER JOIN PC ON PC.model = pr.model
WHERE speed >= 450
