import unittest

from module_03_ci_culture_beginning.homework.hw4.person import Person

class TestPerson(unittest.TestCase):

    def setUp(self):
        self.person = Person(name='Artyom', year_of_birth=1995, address='Khabarovsk')

    def test_get_age(self):
        self.assertEqual(self.person.get_age(), 29)

    def test_get_name(self):
        self.assertEqual(self.person.get_name(), self.person.name)

    def test_get_address(self):
        self.assertEqual(self.person.get_address(), self.person.address)

    def test_set_name(self):
        name = 'Oleg'
        self.person.set_name(name)
        self.assertEqual(self.person.get_name(), name)

    def test_set_address(self):
        address = 'Vladivostok'
        self.person.set_address(address)
        self.assertEqual(self.person.get_address(), address)

    def test_is_homeless(self):
        address = None  # TODO проверьте случай, когда при создании объекта класса Person адрес не указан (то есть
                        #  атрибут self.address будет содержать пустую строку)
        self.person.set_address(address)
        self.assertTrue(self.person.is_homeless())
        # TODO проверьте и второй вариант - когда адрес есть
