import sqlite3
from typing import List, Tuple


def remake_list(truck: List[Tuple[str]]) -> List[str]:
    new_truck_list = list()
    for i in truck:
        x, *_ = i
        new_truck_list.append(x)
    return new_truck_list


def check_if_vaccine_has_spoiled(
        cursor: sqlite3.Cursor,
        truck_number: str
) -> bool:
    result_truck = cursor.execute("""
    SELECT DISTINCT truck_number
    FROM (SELECT *, SUM(CASE WHEN count = 1 THEN 1 END) sum_count
          FROM (SELECT *,
                       CASE
                           WHEN lag(truck_number)
                                    OVER (PARTITION BY truck_number) = truck_number
                               THEN 1 END count
    
                FROM (SELECT *
                      FROM table_truck_with_vaccine
                      WHERE temperature_in_celsius < 16
                         OR temperature_in_celsius > 20
                      ORDER BY timestamp, truck_number))
          GROUP BY truck_number)
    WHERE sum_count >= 3
    """)
    # TODO в SQL есть инструкция BETWEEN, c ней всё проще:
    #  SELECT
    #     EXISTS (
    #         SELECT
    #             1
    #         FROM
    #             `table_truck_with_vaccine`
    #         WHERE
    #             `truck_number` = ?
    #           AND (`temperature_in_celsius` BETWEEN 16 AND 20) = 0
    #     )
    truck_list = remake_list(result_truck.fetchall())
    if truck_number in truck_list:  # TODO просто верните результат действия оператора in: return truck_number in truck_list
        return True
    else:
        return False


if __name__ == '__main__':
    truck_number: str = input('Введите номер грузовика: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        spoiled: bool = check_if_vaccine_has_spoiled(cursor, truck_number)
        print('Испортилась' if spoiled else 'Не испортилась')
        conn.commit()
