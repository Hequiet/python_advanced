SELECT avg(grade) avg_grade, s.full_name
FROM assignments_grades
         INNER JOIN main.students s on s.student_id = assignments_grades.student_id
GROUP BY s.full_name
ORDER BY avg_grade DESC
LIMIT 10