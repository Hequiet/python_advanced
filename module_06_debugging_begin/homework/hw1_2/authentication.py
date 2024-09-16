"""
1. Сконфигурируйте логгер программы из темы 4 так, чтобы он:

* писал логи в файл stderr.txt;
* не писал дату, но писал время в формате HH:MM:SS,
  где HH — часы, MM — минуты, SS — секунды с ведущими нулями.
  Например, 16:00:09;
* выводил логи уровня INFO и выше.

2. К нам пришли сотрудники отдела безопасности и сказали, что, согласно новым стандартам безопасности,
хорошим паролем считается такой пароль, который не содержит в себе слов английского языка,
так что нужно доработать программу из предыдущей задачи.

Напишите функцию is_strong_password, которая принимает на вход пароль в виде строки,
а возвращает булево значение, которое показывает, является ли пароль хорошим по новым стандартам безопасности.
"""

import re
import getpass
import hashlib
import logging

logger = logging.getLogger("password_checker")


def words_file() -> list:
    """
    Функция читающая файл и выбирающая слова в которых больше 4 символов с последующим добавлением их в список
    :return: список слов больше 4 символов
    """
    with open('/usr/share/dict/words', 'r') as file:
        words = file.read().split()
        list_words = list()
        for word in words:
            if len(word) > 4:
                list_words.append(word)
    return list_words


def is_strong_password(password: str) -> bool:
    """
    Функция проверки пароля на сложность. Если в пароле есть слово из списка слов words,
    то функция возвращает True
    :param password: Пароль введенный пользователем
    :return: True
    """
    logger.debug("Начало is_strong_password")
    for word in words:  # TODO использовать в функции глобальные переменные это антипаттерн, передавайте все данные
                        #  через параметры
        if re.search(pattern=word, string=password):
            logger.debug(f"Находится совпадение в пароле. {word}")
            return True
    # TODO можно уменьшить количество итераций, если регэкспами найти все "слова" в пароле (по факту, все комбинации
    #  подстрок из букв) и проверить их вхождение в words

def input_and_check_password() -> bool:
    logger.debug("Начало input_and_check_password")
    password: str = getpass.getpass()

    if not password:
        logger.warning("Вы ввели пустой пароль.")
        return False
    elif is_strong_password(password):
        logger.warning("Вы ввели слишком слабый пароль")
        return False

    try:
        hasher = hashlib.md5()

        hasher.update(password.encode("latin-1"))

        if hasher.hexdigest() == "098f6bcd4621d373cade4e832627b4f6":
            return True
    except ValueError as ex:
        logger.exception("Вы ввели некорректный символ ", exc_info=ex)

    return False


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, filename='stderr.log', format='%(asctime)s %(message)s', datefmt='%H:%M:%S')
    logger.info("Вы пытаетесь аутентифицироваться в Skillbox")
    count_number: int = 3
    logger.info(f"У вас есть {count_number} попыток")
    words = words_file()
    while count_number > 0:
        if input_and_check_password():
            exit(0)
        count_number -= 1

    logger.error("Пользователь трижды ввёл не правильный пароль!")
    exit(1)
