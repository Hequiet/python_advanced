import os

from cats_process import main_process
from cats_threads import main_threads
from cats_coroutine import main_coroutines
import sys
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(parent_dir)
from hw_1.main_hw1 import main_hw1

def main():
    results = {
        "coroutines": {},
        "threads": {},
        "process": {},
        "hw_1": {}
    }
    request_count = [10, 50, 100]
    for count in request_count:
        results['coroutines'][count] = round(main_coroutines(count), 5)
        results['threads'][count] = round(main_threads(count), 5)
        results['process'][count] = round(main_process(count), 5)
        results['hw_1'][count] = round(main_hw1(count), 5)

    with open('result.md', 'w', encoding='utf-8') as f:
        header = '| Кол-во запросов | Coroutines | Threads | Process | hw_1 |\n'
        separator = '|---------------|------------|---------|---------|------|\n'
        f.write(header)
        f.write(separator)
        for count in request_count:
            coroutine_time = results['coroutines'].get(count,'')
            thread_time = results['threads'].get(count,'')
            process_time = results['process'].get(count,'')
            hw_1 = results['hw_1'].get(count,'')
            row = f'| {count} | {coroutine_time} | {thread_time} | {process_time} | {hw_1} |\n'
            f.write(row)


if __name__ == '__main__':
    main()
