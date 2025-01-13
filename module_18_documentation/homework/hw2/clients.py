import json
import time
from os import cpu_count
from threading import Thread
import requests
import logging

logging.basicConfig(level=logging.INFO)


class BookClient:
    URL: str = 'http://0.0.0.0:5000/api/books'
    TIMEOUT: int = 5

    def __init__(self):
        self.session = requests.Session()

    def get_all_books(self, count: int = None) -> dict:
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        count += 1
        return response.json()

    def add_new_book(self, data: dict):
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError('Wrong params. Response message: {}'.format(response.json()))

    def put_book_by_id(self, book_id: int, data: dict):
        response = self.session.put(f'{self.URL}/{book_id}', json=data, timeout=self.TIMEOUT)
        return response.json()

    def patch_book_by_id(self, book_id: int, data: dict):
        response = self.session.patch(f'{self.URL}/{book_id}', json=data, timeout=self.TIMEOUT)
        return response.json()

    def delete_book_by_id(self, book_id: int):
        response = self.session.delete(f'{self.URL}/{book_id}', timeout=self.TIMEOUT)
        return response.json()


class AuthorClient:
    URL: str = 'http://0.0.0.0:5000/api/authors'
    TIMEOUT: int = 5

    def __init__(self):
        self.session = requests.Session()

    def get_all_authors(self) -> dict:
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_author(self, data: dict):
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError('Wrong params. Response message: {}'.format(response.json()))

    def get_author_by_id(self, author_id: int) -> dict:
        response = self.session.get(f'{self.URL}/{author_id}', timeout=self.TIMEOUT)
        return response.json()

    def delete_author_by_id(self, author_id: int):
        response = self.session.delete(f'{self.URL}/{author_id}', timeout=self.TIMEOUT)
        return response.json()


time_list = []


def time_to_work(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        time_end = time.time() - start
        time_list.append(time_end)
        return result

    return wrapper


def thread_work_session(num, author_id):
    for i in range(num):
        author_client.session.get(f'{author_client.URL}/{author_id}', timeout=author_client.TIMEOUT)


def thread_work(num, author_id):
    for i in range(num):
        author_client.get_author_by_id(author_id)


class APITester:
    @time_to_work
    def thread_request(self, func, number):
        if func == 'session':
            thread1 = Thread(target=thread_work_session, args=(int(number / 4), 3))
            thread2 = Thread(target=thread_work_session, args=(int(number / 4), 3))
            thread3 = Thread(target=thread_work_session, args=(int(number / 4), 3))
            thread4 = Thread(target=thread_work_session, args=(int(number / 4), 3))
        elif func == 'without session':
            thread1 = Thread(target=thread_work, args=(int(number / 4), 3))
            thread2 = Thread(target=thread_work, args=(int(number / 4), 3))
            thread3 = Thread(target=thread_work, args=(int(number / 4), 3))
            thread4 = Thread(target=thread_work, args=(int(number / 4), 3))
        thread1.start()
        thread2.start()
        thread3.start()
        thread4.start()
        thread1.join()
        thread2.join()
        thread3.join()
        thread4.join()

    @time_to_work
    def without_thread_request_session(self, number, author_id):

        for _ in range(number):
            author_client.session.get(f'{author_client.URL}/{author_id}', timeout=author_client.TIMEOUT)

    @time_to_work
    def without_thread_request(self, number, author_id):
        for _ in range(number):
            author_client.get_author_by_id(author_id)


if __name__ == '__main__':
    client = BookClient()
    author_client = AuthorClient()
    tester = APITester()
    count_request = [10, 100, 1000]

    for numb in count_request:
        tester.without_thread_request_session(numb, 3)
    print(f'Время выполнения \t 10 запросов:\t {time_list[0]},\n'
          f'с сессией\t\t\t 100 запросов:\t {time_list[1]},\n'
          f'без потоков\t\t\t 1000 запросов:\t {time_list[2]}',end='\n\n')

    time_list.clear()

    for numb in count_request:
        tester.without_thread_request(numb, 3)
    print(f'Время выполнения \t 10 запросов:\t {time_list[0]},\n'
          f'без сессии\t\t\t 100 запросов:\t {time_list[1]},\n'
          f'без потоков\t\t\t 1000 запросов:\t {time_list[2]}',end='\n\n')

    time_list.clear()

    for numb in count_request:
        tester.thread_request('session', numb)
    print(f'Время выполнения \t 10 запросов:\t {time_list[0]},\n'
          f'с сессией\t\t\t 100 запросов:\t {time_list[1]},\n'
          f'с потоками\t\t\t 1000 запросов:\t {time_list[2]}',end='\n\n')

    time_list.clear()

    for numb in count_request:
        tester.thread_request('without session', numb)
    print(f'Время выполнения \t 10 запросов:\t {time_list[0]},\n'
          f'без сессии\t\t\t 100 запросов:\t {time_list[1]},\n'
          f'с потоками\t\t\t 1000 запросов:\t {time_list[2]}',end='\n\n')
