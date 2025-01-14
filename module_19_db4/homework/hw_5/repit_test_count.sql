SELECT sg.group_id,
       count_table.ych               as "Число учеников",
       avg_table.avych               as "Средняя оценка",
       count_grade_table.count_garde as "Кол-во не сдавших",
       sum_dead_line.sum_date        as "Кол-во не успевших",
       count(repit.group_id)         as "Кол-во пересдающих"
FROM students_groups sg
         LEFT JOIN (SELECT sgi.group_id, COUNT(DISTINCT s.full_name) as ych
                    FROM students_groups sgi
                             join main.students s on sgi.group_id = s.group_id
                    GROUP BY sgi.group_id) as count_table ON sg.group_id = count_table.group_id
         LEFT JOIN (SELECT sgi.group_id, round(avg(ag.grade), 2) as avych
                    FROM students_groups sgi
                             JOIN main.assignments a on sgi.group_id = a.group_id
                             JOIN main.assignments_grades ag on a.assisgnment_id = ag.assisgnment_id
                    GROUP BY sgi.group_id) as avg_table ON avg_table.group_id = sg.group_id
         LEFT JOIN (SELECT a.group_id,
                           count(ag.grade) as count_garde
                    FROM assignments a
                             INNER JOIN main.assignments_grades ag
                                        ON ag.assisgnment_id = a.assisgnment_id
                    WHERE ag.grade = 0
                    GROUP BY a.group_id) as count_grade_table ON count_grade_table.group_id = sg.group_id
         LEFT JOIN (SELECT sgi.group_id, sum(CASE WHEN ag.date > a.due_date THEN 1 END) as sum_date
                    FROM students_groups sgi
                             JOIN main.assignments a on sgi.group_id = a.group_id
                             JOIN main.assignments_grades ag on a.assisgnment_id = ag.assisgnment_id
                    GROUP BY sgi.group_id) as sum_dead_line ON sg.group_id = sum_dead_line.group_id
         LEFT JOIN (SELECT group_id, s.student_id
                    FROM students s
                             JOIN (SELECT ag.student_id
                                   FROM assignments_grades ag
                                            JOIN main.assignments a ON ag.assisgnment_id = a.assisgnment_id
                                   GROUP BY ag.student_id
                                   HAVING count(student_id) > count(DISTINCT ag.assisgnment_id)) table1
                                  ON table1.student_id = s.student_id) as repit
                   ON repit.group_id = sg.group_id
GROUP BY sg.group_id