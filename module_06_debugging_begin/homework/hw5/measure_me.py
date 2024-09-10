"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""
import logging
import random
import re
from typing import List

logger = logging.getLogger(__name__)


def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug("Leave get_data_line")


def measure_me(nums: List[int]) -> List[List[int]]:
    logger.info("Enter measure_me")
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")

                    right -= 1

    logger.info("Leave measure_me")

    return results


def time_count() -> str:
    """
    Функция открывающая файл логов, достающая из него время, разносящая времени по двум списками входа и выхода
     из функции по парно, затем вычитает один список из другого и суммирует разницу.
    :return: Строку с результатом вычисления
    """
    with open('measure_me.log', 'r', encoding='utf-8') as file:
        a = file.read().split()
        enter_list: list = list()
        leave_list: list = list()
        count: int = 1
        for elem in a:
            if re.search(r'\d{2}:\d{2}:\d{2},\d{3}', elem):
                if count == 1:
                    enter_list.append(float(elem[6:].replace(',', '.')))
                    count += 1
                else:
                    leave_list.append(float(elem[6:].replace(',', '.')))
                    count -= 1
    count_time: float = float()
    for m, n in zip(enter_list, leave_list):
        b = n - m
        count_time += round(b, 4)
    logger.info(f'Время выполнения функции {round(count_time, 4)}')
    return f'Время выполнения функции {round(count_time, 4)}'


if __name__ == "__main__":
    logging.basicConfig(level="INFO", filename='measure_me.log', filemode='w', format='%(asctime)s %(message)s')
    for it in range(15):
        data_line = get_data_line(10 ** 3)
        measure_me(data_line)
    print(time_count())
