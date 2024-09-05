import unittest
import warnings

from module_05_processes_and_threads.homework.hw2.remote_execution import app


def ignore_warnings(test_func):
    def do_test(self, *args, **kwargs):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", ResourceWarning)
            test_func(self, *args, **kwargs)

    return do_test


class TestRemoteExecution(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.app = app.test_client()
        self.base_url = '/run_code'

    fields = {
        'code': "print('a')",
        'timeout': 5
    }

    @ignore_warnings
    def test_timeout(self):
        self.fields.update({'code': "print('hello')", 'timeout': 0})
        response = self.app.post(self.base_url, data=self.fields)
        response_text = response.data.decode()
        self.assertEqual(response_text, 'Ошибка кода: Код не успел выполниться')

    def test_wrong_word(self):
        self.fields.update({'timeout': 55})
        response = self.app.post(self.base_url, data=self.fields)
        response_text = response.data.decode()
        self.assertIn('Неверный ввод', response_text)

    def test_shell_true(self):
        self.fields.update({'code': 'shell = True', 'timeout': 5})
        response = self.app.post(self.base_url, data=self.fields)
        response_text = response.data.decode()
        self.assertEqual(response_text, 'Небезопасный ввод: Введена небезопасная команда shell = True')


if __name__ == '__main__':
    unittest.main()
