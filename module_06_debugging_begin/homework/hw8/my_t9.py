"""
У нас есть кнопочный телефон (например, знаменитая Nokia 3310), и мы хотим,
чтобы пользователь мог проще отправлять СМС. Реализуем своего собственного клавиатурного помощника.

Каждой цифре телефона соответствует набор букв:
* 2 — a, b, c;
* 3 — d, e, f;
* 4 — g, h, i;
* 5 — j, k, l;
* 6 — m, n, o;
* 7 — p, q, r, s;
* 8 — t, u, v;
* 9 — w, x, y, z.

Пользователь нажимает на клавиши, например 22736368, после чего на экране печатается basement.

Напишите функцию my_t9, которая принимает на вход строку, состоящую из цифр 2–9,
и возвращает список слов английского языка, которые можно получить из этой последовательности цифр.
"""
import re
from typing import List

T9_KEY = {2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz'}


def my_t9(input_numbers: str) -> List[str]:
    '''
    Функция считывает слова из файла, затем переводит введенные цифры в наборы букв по которым необходимо искать,
    затем создается паттерн для поиска через регулярные выражения и далее ищется в списке слов из файли.
    :param input_numbers: Введенное число
    :return: Список слов подходящих паттерну
    '''
    with open('/usr/share/dict/words', 'r') as file:
        words = file.read().split()
    numb_letters_2 = ['[' + T9_KEY[int(numb)] + ']' for numb in list(input_numbers)]
    pattern = '^' + ''.join(numb_letters_2) + '$'
    list_word = [word for word in words if re.search(pattern, word.lower())]
    return list_word


if __name__ == '__main__':
    numbers: str = input()
    words: List[str] = my_t9(numbers)
    print(*words, sep='\n')
