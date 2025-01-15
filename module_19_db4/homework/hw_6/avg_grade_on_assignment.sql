SELECT a.assignment_text AS "Задание", round(avg(grade), 2) AS "Средяняя оценка"
FROM assignments_grades ag
         JOIN main.assignments a on a.assisgnment_id = ag.assisgnment_id
WHERE ag.assisgnment_id IN (SELECT assisgnment_id
                            FROM assignments
                            WHERE assignment_text LIKE "прочитать%"
                               OR assignment_text LIKE "выучить%")
GROUP BY ag.assisgnment_id;