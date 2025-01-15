SELECT min(count_assisg)           as min_count,
       max(count_assisg)           as max_count,
       round(avg(count_assisg), 0) as avg_count
FROM (SELECT s.group_id, count(ag.assisgnment_id) as count_assisg
      FROM students_groups s
               INNER JOIN main.assignments a on s.group_id = a.group_id
               INNER JOIN main.assignments_grades ag on a.assisgnment_id = ag.assisgnment_id
      WHERE a.due_date < ag.date
      GROUP BY s.group_id) as t1