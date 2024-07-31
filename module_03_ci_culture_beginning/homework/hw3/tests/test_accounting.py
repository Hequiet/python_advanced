import unittest

from module_03_ci_culture_beginning.homework.hw3.accounting import app
# TODO Надо также импортировать и storage, а в setUpClass проапдейтить (метод update) его словарём с тестовыми данными


class TestAccounting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app = app.test_client()
        cls.storage = {'20210503': 30, '20210324': 15, '20210223': 25}
        # cls.empty_storage = dict()

    def test_add(self):
        """
        Функция проверки работы endpointa /add/
        """
        self.base_url = '/add/'
        for key, value in self.storage.items():
            response = self.app.get(self.base_url + key + '/' + str(value))
            self.assertEqual(response.status_code, 200)
            # TODO ... и проверить не только код, но и то, что результат добавления верный. Аналогично и других тестах

    def test_calculate(self):
        """
        Функция проверки работы endpointa /calculate/
        """
        self.base_url = '/calculate/'
        for key in self.storage.keys():
            response = self.app.get(self.base_url + key[:4])
            self.assertEqual(response.status_code, 200)

    def test_calculate_with_month(self):
        """
        Функция проверки работы endpointa /calculate/month/
        """
        self.base_url = '/calculate/'
        for key in self.storage.keys():
            response = self.app.get(self.base_url + key[:4] + '/' + key[4:6])
            self.assertEqual(response.status_code, 200)

    def test_add_right_date(self):
        """
        Функция проверки работы endpointa /add/ с некорректной датой
        """
        self.base_url = '/add/'
        with self.assertRaises(Exception):
            self.app.get(self.base_url + '202105/30')

    def test_add_with_empty_storage(self):
        """
        Функция проверки работы endpointa /calculate/ с пустым storage
        """
        self.base_url = '/calculate/'
        with self.assertRaises(KeyError):
            self.app.get(self.base_url + '20210305')
