import unittest
from redirect import Redirect


class TestRedirect(unittest.TestCase):

    def test_stdout_and_stderr(self):
        with open('stdout_test.txt', 'w') as file_out:
            with open('stderr_test.txt', 'w') as file_err:
                with Redirect(stdout=file_out, stderr=file_err):
                    print('Hello stdout.txt')
                    raise Exception('Hello stderr.txt')
        with open('stdout_test.txt', 'r') as file:
            self.assertEqual('Hello stdout.txt\n', file.read())
        with open('stderr_test.txt', 'r') as file:
            self.assertIn('Exception: Hello stderr.txt', file.read())

    def test_stderr(self):
        with open('stderr_test.txt', 'w') as file_err:
            with Redirect(stderr=file_err):
                print('Hello stdout.txt')
                raise Exception('Hello stderr.txt')
        with open('stderr_test.txt', 'r') as file:
            self.assertIn('Exception: Hello stderr.txt', file.read())


if __name__ == '__main__':
    unittest.main()
    # with open('test_results.txt', 'a') as test_file_stream:
    #     runner = unittest.TextTestRunner(stream=test_file_stream)
    #     unittest.main(testRunner=runner)
