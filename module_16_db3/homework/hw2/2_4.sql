SELECT customer.full_name AS 'Покупатель',
       "order".order_no AS 'Номер заказа'
FROM customer
         INNER JOIN "order" ON customer.customer_id = "order".customer_id
WHERE "order".manager_id IS NULL