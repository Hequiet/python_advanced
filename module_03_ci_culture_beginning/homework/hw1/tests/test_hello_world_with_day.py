import unittest
from freezegun import freeze_time
import datetime

from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app

GREETINGS = (
    'Хорошего понедельника',
    'Хорошего вторника',
    'Хорошей среды',
    'Хорошего четверга',
    'Хорошей пятницы',
    'Хорошей субботы',
    'Хорошего воскресенья'
)


class TestMaxNumberApp(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    def test_can_get_correct_username_with_weekdate(self):
        """
        функция для проверки превильности имя пользователя, и проверки дня недели
        """
        username = 'username'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertTrue(username in response_text)
        self.assertNotIn(username, GREETINGS)
        datetimes = (datetime.datetime(2012, 1, day) for day in range(1, 8))
        for i in datetimes:
            with freeze_time(i):
                response = self.app.get(self.base_url + username)
                response_text = response.data.decode()
                self.assertTrue(GREETINGS[datetime.datetime.today().weekday()] in response_text)
        # TODO в таких случаях удобнее делать тест c self.subTest, тогда при первом неверном assert тест не завершится,
        #  а выполнятся все "кейсы" и будет отчёт для каких значений тесты провалились, а для каких были успешны
