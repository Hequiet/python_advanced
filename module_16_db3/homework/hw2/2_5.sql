SELECT c1.full_name AS 'Покупатель 1',
       c1.city AS 'Город 1',
       c2.full_name AS 'Покупатель 2',
       c2.city AS 'Город 2',
       m.full_name AS 'Менеджер',
       m.city AS 'Город Менеджера'
FROM customer c1
INNER JOIN manager m ON c1.manager_id = m.manager_id
INNER JOIN customer c2 ON c1.manager_id = c2.manager_id
WHERE c1.city = c2.city AND c1.full_name != c2.full_name AND c1.city = m.city