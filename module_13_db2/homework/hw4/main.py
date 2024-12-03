import sqlite3


def ivan_sovin_the_most_effective(
        cursor: sqlite3.Cursor,
        name: str,
) -> None:
    global EFFECTIVE_MAN

    cursor.execute(f"""
    SELECT name, salary FROM table_effective_manager WHERE name LIKE "%{name.title()}%"
    """)
    result = cursor.fetchall()
    if len(result) > 1:
        raise TypeError("Уточните запрос")
    elif len(result) == 0:
        raise TypeError('Людей не найдено')
    name_man, salary_man = result[0][0], result[0][1]
    print(f'Сравниваем ЗП {name_man} с ЗП главного менеджера')

    if salary_man < EFFECTIVE_MAN:
        print(f'ЗП {name_man} составляет {salary_man}, что меньше {EFFECTIVE_MAN}')
        cursor.execute(f"""
        UPDATE table_effective_manager SET salary = ? WHERE name = ?
        """, (round(salary_man * 1.1), name_man))
        print(f'Повышаем ЗП. Теперь она составляет {round(salary_man * 1.1)}')
    else:
        print(f'ЗП {name_man} превысила {EFFECTIVE_MAN}. Сотрудник увольняется')
        cursor.execute("""
        DELETE FROM table_effective_manager WHERE name = ?
        """, (name_man,))


if __name__ == '__main__':
    name: str = input('Введите имя сотрудника: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        ivan_salary = cursor.execute("""
        SELECT salary FROM table_effective_manager WHERE name = 'Иван Совин'
        """)
        EFFECTIVE_MAN, *_ = ivan_salary.fetchone()
        ivan_sovin_the_most_effective(cursor, name)
        conn.commit()
