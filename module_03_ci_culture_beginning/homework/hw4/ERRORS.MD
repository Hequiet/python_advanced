# Исходный код
```python
class Person:
    def __init__(self, name: str, year_of_birth: int, address: str = '') -> None:
        self.name: str = name
        self.yob: int = year_of_birth
        self.address: str = address

    def get_age(self) -> int:
        now: datetime.datetime = datetime.datetime.now()
        return self.yob - now.year

    def get_name(self) -> str:
        return self.name

    def set_name(self, name: str) -> None:
        self.name = self.name

    def set_address(self, address: str) -> None:
        self.address == address

    def get_address(self) -> str:
        return self.address

    def is_homeless(self) -> bool:
        '''
        returns True if address is not set, false in other case
        '''
        return address is None
```
***
## Общий код
Для начала необходимо импортировать библиотеку datetime <br>
```python
    import datetime
```
***
## Функция get_age
Затем изменить порядок на возврате, иначе возвращается отрицательный возраст:
```python
    return now.year - self.yob
```
***
## Функция set_age
Необходимо поменять присваивание
```python
    def set_name(self, name: str) -> None:
        self.name = name
```
***
## Функция set_address
Необходимо поменять присваивание
```python
    def set_address(self, address: str) -> None:
        self.address = address
```
***
## Функция is_homeless
Необходимо поенять вывод
```python
    def is_homeless(self) -> bool:
        '''
        returns True if address is not set, false in other case
        '''
        return self.address is None
```
