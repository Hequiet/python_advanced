import logging
import threading
import queue
import time
from random import randint, randrange, random, uniform
from time import sleep

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


class Task:
    def __init__(self, priority, description):
        self.priority = priority
        self.description = description


TASKS = [Task(priority=1, description='task 1'), Task(priority=5, description='task 2'),
         Task(priority=4, description='task 3'), Task(priority=7, description='task 4'),
         Task(priority=2, description='task 5'), Task(priority=8, description='task 6'),
         Task(priority=6, description='task 7'), Task(priority=3, description='task 8')]


class Producer(threading.Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        logger.info(f'{__class__.__name__}: Running')
        for task in TASKS:
            self.queue.put((task.priority, task))
        logger.info(f'{__class__.__name__}: Done')


class Customer(threading.Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):

        logger.info(f'{__class__.__name__}: Running')
        while True:
            start = time.time()
            prior, task = self.queue.get()
            sleep(uniform(0, 1))
            logger.info(f'>running {task.description}(priority={prior}) \t sleep({time.time() - start})')
            if self.queue.empty():
                break
        logger.info(f'{__class__.__name__}: Done')


if __name__ == '__main__':
    main_queue = queue.PriorityQueue()
    producer = Producer(main_queue)
    customer = Customer(main_queue)
    producer.start()
    customer.start()
    producer.join()
    customer.join()
