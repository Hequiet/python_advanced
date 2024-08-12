"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest
from hw1_registration import app


class TestRegistration(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.app = app.test_client()
        self.base_url = '/registration'

    fields = {
        'email': 'test@mail.ru',
        'phone': 9998884466,
        'name': 'Artem',
        'address': 'Petrovichi',
        'index': 444555,
        'comment': 'Da da',
        'phone2': 9997775566,
    }

    def test_right_fields(self):
        '''
        Функция тестирующая что все ввелось верно
        '''
        right_message = ('Successfully registered user test@mail.ru with phone +79998884466\n'
                         '</br>Class number +79997775566')
        response = self.app.post(self.base_url, data=self.fields)
        response_text = response.data.decode()
        self.assertEqual(response_text, right_message)

    def test_wrong_email(self):
        '''
        Функция проверяющая поле на пустоту, введение цифр и e-mail без @
        '''
        wrong_values = ('', 55555, 'testmail.ru')
        for value in wrong_values:
            with self.subTest(value=value):
                email = {'email': value}
                self.fields.update(email)
                response = self.app.post(self.base_url, data=self.fields)
                response_code = response.status_code
                self.assertEqual(response_code, 400)

    def test_wrong_number(self):
        '''
        Функция проверяющая поле на пустоту, введение строки и чисел меньше 100_000_000 и больше 9_999_999_999
        '''
        wrong_number = ('', '24234', 12345678999, 123456789)
        for value in wrong_number:
            with self.subTest(value=value):
                phone = {'phone': value}
                self.fields.update(phone)
                response = self.app.post(self.base_url, data=self.fields)
                response_code = response.status_code
                self.assertEqual(response_code, 400)

    def test_wrong_name(self):
        '''
        Функция проверяющая поле на пустоту
        '''
        wrong_name = {'name': ''}
        self.fields.update(wrong_name)
        response = self.app.post(self.base_url, data=self.fields)
        response_code = response.status_code
        self.assertEqual(response_code, 400)

    def test_wrong_address(self):
        '''
        Функция проверяющая поле на пустоту
        '''
        wrong_address = {'address': ''}
        self.fields.update(wrong_address)
        response = self.app.post(self.base_url, data=self.fields)
        response_code = response.status_code
        self.assertEqual(response_code, 400)

    def test_wrong_index(self):
        '''
        Функция проверяющая поле на пустоту
        '''
        wrong_index = {'index': ''}
        self.fields.update(wrong_index)
        response = self.app.post(self.base_url, data=self.fields)
        response_code = response.status_code
        self.assertEqual(response_code, 400)

    def test_wrong_comment(self):
        '''
        Функция проверяющая поле на пустоту
        '''
        wrong_comment = {'comment': ''}
        self.fields.update(wrong_comment)
        response = self.app.post(self.base_url, data=self.fields)
        response_code = response.status_code
        self.assertEqual(response_code, 400)

    def test_wrong_phone2(self):
        '''
        Функция проверяющая поле на пустоту, введение строки и чисел меньше 100_000_000 и больше 9_999_999_999
        '''
        wrong_number = ('', '24234', 12345678999, 123456789)
        for value in wrong_number:
            with self.subTest(value=value):
                phone = {'phone2': value}
                self.fields.update(phone)
                response = self.app.post(self.base_url, data=self.fields)
                response_code = response.status_code
                self.assertEqual(response_code, 400)


if __name__ == '__main__':
    unittest.main()
