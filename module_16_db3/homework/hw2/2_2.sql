SELECT  customer.full_name  AS 'Покупатель'
FROM customer
LEFT JOIN "order" ON customer.customer_id = "order".customer_id
WHERE order_no IS NULL
