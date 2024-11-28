import random
import sqlite3

NAME_TEAM_SECOND = ['Сапог', 'Автомобиль', 'Жираф', 'Конь', 'Дом', 'Гантель', 'Бутыль']
NAME_TEAM_FIRST = ['Ржавый', 'Белый', 'Быстрый', 'Летящий', 'Стремительный', 'Красивый']
COUNTRY_NAME = ['RU', 'EU', 'UK', 'GR']
LEVEL_TEAM = ['Слабая', 'Средняя', 'Сильная']


def command_maker(num_lvl):
    help_list = list()
    for _ in range(32):
        help_list.append((f'{random.choice(NAME_TEAM_FIRST)} {random.choice(NAME_TEAM_SECOND)}',
                          random.choice(COUNTRY_NAME), LEVEL_TEAM[num_lvl]))
    return help_list


NAME_TEAM_STRONG = command_maker(2)
NAME_TEAM_MID = command_maker(1)
NAME_TEAM_WEAK = command_maker(0)


def generate_test_data(
        cursor: sqlite3.Cursor,
        number_of_groups: int
) -> None:
    cursor.execute("DELETE FROM uefa_commands")
    cursor.execute("DELETE FROM uefa_draw")
    insert_command = ("INSERT INTO uefa_commands (command_name, command_country, command_level)"
                      " VALUES (?, ?, ?)")
    cursor.executemany(insert_command, (NAME_TEAM_STRONG))
    cursor.executemany(insert_command, (NAME_TEAM_MID))
    cursor.executemany(insert_command, (NAME_TEAM_WEAK))

    for group_numb in range(1, number_of_groups + 1):
        group = list()
        lvl_list = [0, 1, 1, 2]
        for i in lvl_list:
            cursor.execute(f"""
                            SELECT command_number FROM uefa_commands WHERE command_level = "{LEVEL_TEAM[i]}"
                             ORDER BY random() LIMIT 1
                            """)
            team = cursor.fetchone()
            cursor.execute(f"""
            UPDATE uefa_commands SET command_level = '{LEVEL_TEAM[i]}-Занятая' WHERE command_number = {team[0]}
            """)

            data = (group_numb,)
            data = data + team
            group.append(data)
        cursor.executemany(f"""
        INSERT INTO uefa_draw (group_number, command_number) VALUES (?, ?)
        """, group)


if __name__ == '__main__':
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        generate_test_data(cursor, number_of_groups)
        conn.commit()
