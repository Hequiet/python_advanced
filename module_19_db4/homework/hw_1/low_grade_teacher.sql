SELECT  t.full_name
FROM assignments_grades
         LEFT OUTER JOIN main.assignments a on a.assisgnment_id = assignments_grades.assisgnment_id
         LEFT OUTER JOIN main.teachers t on a.teacher_id = t.teacher_id
GROUP BY t.full_name
ORDER BY avg(grade)
LIMIT 1