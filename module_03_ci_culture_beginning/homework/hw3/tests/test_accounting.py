import unittest

from module_03_ci_culture_beginning.homework.hw3.accounting import app
from module_03_ci_culture_beginning.homework.hw3.accounting import storage


#  Надо также импортировать и storage, а в setUpClass проапдейтить (метод update) его словарём с тестовыми данными


class TestAccounting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        cls.app = app.test_client()
        cls.storage = storage
        # TODO а теперь добавьте тестовые данные:
        cls.storage.update({'20210503': 30, '20210324': 15, '20210223': 25})
        print(cls.storage)

    def test_add(self):
        """
        Функция проверки работы endpointa /add/
        """
        check_dict = {'20210503': 30, '20220324': 15, '20210223': 25}
        right_response = ["{'20210503': 30, '20210324': 15, '20210223': 25, 2021: {'total': 30, 5: 30}}",
                          "{'20210503': 30, '20210324': 15, '20210223': 25, 2021: "
                          "{'total': 30, 5: 30}, 2022: {'total': 15, 3: 15}}",
                          "{'20210503': 30, '20210324': 15, '20210223': 25, "
                          "2021: {'total': 55, 5: 30, 2: 25}, 2022: {'total': 15, 3: 15}}"]
        self.base_url = '/add/'
        for key, value in check_dict.items():
            response = self.app.get(self.base_url + key + '/' + str(value))
            with self.subTest():
                self.assertIn(response.data.decode(), right_response)
                self.assertEqual(response.status_code, 200)
        #  ... и проверить не только код, но и то, что результат добавления верный. Аналогично и других тестах

    def test_calculate(self):
        """
        Функция проверки работы endpointa /calculate/
        """
        check_year = (2021, 2022)
        right_response = ['Итоговая сумма за <i>2021</i> год: <i>55</i> рублей',
                          'Итоговая сумма за <i>2022</i> год: <i>15</i> рублей']
        self.base_url = '/calculate/'
        for key in check_year:
            response = self.app.get(self.base_url + str(key))
            with self.subTest():
                self.assertEqual(response.status_code, 200)
                self.assertIn(response.data.decode(), right_response)

    def test_calculate_with_month(self):
        """
        Функция проверки работы endpointa /calculate/month/
        """
        check_dict = {'2021': 5, '2022': 3}
        right_response = ('За <i>5</i> месяц <i>2021</i> года потрачено: <i>30</i> рублей',
                          'За <i>3</i> месяц <i>2022</i> года потрачено: <i>15</i> рублей')
        self.base_url = '/calculate/'
        for key, values in check_dict.items():
            response = self.app.get(self.base_url + key + '/' + str(values))
            self.assertIn(response.data.decode(), right_response)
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
