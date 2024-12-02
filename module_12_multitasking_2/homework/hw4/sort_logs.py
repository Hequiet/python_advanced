import threading
import time
import logging
from datetime import datetime
from queue import Queue
from typing import List
import requests

logging.basicConfig(
    filename='log_time.log', filemode='w',
    format='%(message)s',
    level=logging.INFO
)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

que = Queue()


def worker():
    time_to_work = 5
    timeout = time.time() + time_to_work
    while True:
        stamp = datetime.now().timestamp()
        req = requests.get(f'http://127.0.0.1:8080/timestamp/{str(stamp)}')
        que.put(f'{stamp} {req.text}')
        if timeout < time.time():
            break
        time.sleep(1)


if __name__ == '__main__':
    threads: List[threading.Thread] = []

    for _ in range(5):
        stamp = datetime.now().timestamp()
        thread = threading.Thread(target=worker, args=())
        thread.start()
        threads.append(thread)
        time.sleep(1)

    for thread in threads:
        thread.join()
    while not que.empty():
        logger.info(que.get())
        que.task_done()
