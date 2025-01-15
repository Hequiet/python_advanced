SELECT full_name
FROM students
WHERE group_id = (SELECT group_id
                  FROM assignments
                  WHERE teacher_id = (SELECT t.teacher_id
                                      FROM assignments_grades
                                               LEFT OUTER JOIN main.assignments a
                                                               on a.assisgnment_id = assignments_grades.assisgnment_id
                                               LEFT OUTER JOIN main.teachers t on a.teacher_id = t.teacher_id
                                      GROUP BY t.full_name
                                      ORDER BY avg(grade) desc
                                      LIMIT 1))