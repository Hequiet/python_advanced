"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_TO_OUTPUT_FILE = os.path.join(BASE_DIR, 'output_file.txt')


def get_summary_rss(ps_output_file_path: str) -> str:
    """
    Функция проводящая построчное чтение файла с последующим подсчетом цифр с 6 столбца и переводом их в удобный для
    чтения формат(мб, кб и тд)
    :param ps_output_file_path: Путь до файла output_file.txt
    :type: str
    :return: Текст с перевенным в удобный формат объемом памяти
    :rtype: str
    """
    count_memory = 0
    count_div = 0
    with open(ps_output_file_path, 'r', encoding='utf-8') as file:
        for line in file.readlines()[1:]:
            data = line.split()[5]
            count_memory += int(data)
    while count_memory > 1024:
        if count_div > 3:
            return 'Слишком большое число'
        count_memory /= 1024
        count_div += 1
    if count_div == 0:
        return f'Потребляется {round(count_memory, 2)} б памяти'
    elif count_div == 1:
        return f'Потребляется {round(count_memory, 2)} Kб памяти'
    elif count_div == 2:
        return f'Потребляется {round(count_memory, 2)} Мб памяти'
    else:
        return f'Потребляется {round(count_memory, 2)} Гб памяти'


if __name__ == '__main__':
    path: str = PATH_TO_OUTPUT_FILE
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
