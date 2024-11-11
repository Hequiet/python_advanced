import logging
import random
import threading
from threading import Lock
import time
from typing import List


SITS: int = 90
TOTAL_TICKETS: int = 10
LOCK = Lock()
logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


class Director(threading.Thread):
    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.lock = semaphore
        logger.info('Director started work')

    def run(self):
        global TOTAL_TICKETS, SITS
        while SITS:
            if TOTAL_TICKETS < 4:
                with self.lock:
                    new_ticket = 10 - TOTAL_TICKETS
                    if new_ticket > SITS:
                        new_ticket = SITS
                    TOTAL_TICKETS += new_ticket
                    SITS -= new_ticket
                    logger.info(f'Director print {new_ticket} ticket')
                    logger.info(f'Left {SITS} sits')
        logger.info('Director stop printing')

class Seller(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.tickets_sold: int = 0
        logger.info('Seller started work')

    def run(self) -> None:
        global TOTAL_TICKETS
        is_running: bool = True
        while is_running:
            self.random_sleep()
            with self.sem:
                if TOTAL_TICKETS <= 0:
                    break
                self.tickets_sold += 1
                TOTAL_TICKETS -= 1
                logger.info(f'{self.name} sold one;  {TOTAL_TICKETS} left')
        logger.info(f'Seller {self.name} sold {self.tickets_sold} tickets')

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


def main() -> None:
    semaphore: threading.Semaphore = threading.Semaphore()
    director = Director(semaphore=semaphore)
    director.start()
    sellers: List[Seller] = []
    for _ in range(4):
        seller = Seller(semaphore)
        seller.start()
        sellers.append(seller)

    for seller in sellers:
        seller.join()


if __name__ == '__main__':
    main()
