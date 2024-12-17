SELECT DISTINCT pro.maker, l.speed FROM Product pro
JOIN Laptop l ON l.model = pro.model
WHERE l.hd >= 10
