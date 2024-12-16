SELECT c.full_name AS 'Покупатель',
       m.full_name AS 'Продавец',
       purchase_amount AS 'Стоимость',
       date AS 'Дата'
FROM "order"
INNER JOIN customer AS c ON "order".customer_id = c.customer_id
INNER JOIN manager AS m ON "order".manager_id = m.manager_id