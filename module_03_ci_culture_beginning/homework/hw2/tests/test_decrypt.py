import unittest

from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt


class TestDecrypt(unittest.TestCase):
    def test_one_point(self):
        """
        Функция проверяющая слово на првильность расшифровки
        """
        self.assertEqual(decrypt('абра-кадабра.'), 'абра-кадабра')

    def test_two_point(self):
        """
        Функция проверяющая список слов на правильность расшифровки
        """
        check_words = ['абраа..-кадабра', 'абраа..-.кадабра', 'абра--..кадабра', 'абрау...-кадабра']
        for word in check_words:
            with self.subTest(i=word):
                self.assertEqual(decrypt(word), 'абра-кадабра')

    def test_many_points(self):
        """
        Функция проверяющая список слов на правильность расшифровки с прроверкой их наличия в right_word
        """
        check_words = ['абра........', 'абр......a.', '1..2.3', '1.......................']
        right_words = ['', 'a', '23']
        for word in check_words:
            with self.subTest(i=word):
                self.assertIn(decrypt(word), right_words)
