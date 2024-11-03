import sqlite3


def needy_people(cursor):
    cursor.execute('SELECT COUNT(id) FROM salaries s WHERE salary * 12 < 5000')
    print(f'Людей за чертой бедности находятся: {cursor.fetchall()[0][0]}')


def mid_salary(cursor):
    cursor.execute('SELECT ROUND(AVG(salary),2) FROM salaries s')
    print(f'Средняя ЗП составляет: {cursor.fetchall()[0][0]}')
    cursor.execute(
        'SELECT ('
        '(SELECT MIN(salary) FROM '
        '(SELECT * FROM '
        'salaries s ORDER BY salary '
        'LIMIT (SELECT COUNT(*)/2 FROM salaries s2 ) OFFSET (SELECT COUNT(*)/2 FROM salaries s2 )))'
        ' + '
        '(SELECT MIN(salary) FROM '
        '(SELECT * FROM '
        'salaries s ORDER BY salary '
        'LIMIT (SELECT COUNT(*)/2 FROM salaries s2 ) OFFSET (SELECT COUNT(*)/2 FROM salaries s2 )))) / 2')
    print(f'Медианная ЗП составляет: {cursor.fetchall()[0][0]}')


def social_inequality(cursor):
    cursor.execute('SELECT 100 * ROUND('
                   '(ROUND('
                   '(SELECT SUM(salary) FROM '
                   '(SELECT salary FROM salaries s ORDER BY salary ASC LIMIT (SELECT COUNT(*)*0.1 FROM salaries s2))), 5)'
                   ' / '
                   'ROUND('
                   '(SELECT SUM(salary) FROM '
                   '(SELECT salary FROM salaries s ORDER BY salary DESC LIMIT (SELECT COUNT(*)*0.9 FROM salaries s2))), 5)),'
                   ' 3)')
    print(f'Социальное неравенство составляет: {cursor.fetchall()[0][0]}')


if __name__ == '__main__':
    with sqlite3.connect("hw_4_database.db") as conn:
        cursor = conn.cursor()
        needy_people(cursor)
        mid_salary(cursor)
        social_inequality(cursor)
