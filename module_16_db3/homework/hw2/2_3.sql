SELECT "order".order_no AS 'Номер заказа',
       customer.full_name AS 'Покупатель',
       manager.full_name AS 'Продавец'
FROM "order"
INNER JOIN customer ON "order".customer_id = customer.customer_id
INNER JOIN manager ON "order".manager_id = manager.manager_id
WHERE manager.city != customer.city