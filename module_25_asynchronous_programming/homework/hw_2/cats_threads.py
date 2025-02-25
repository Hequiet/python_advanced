import concurrent.futures
import time

import requests
from pathlib import Path

URL = 'https://cataas.com/cat'
CATS_WE_WANT = 10
OUT_PATH = Path(__file__).parent / 'cats_threads'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()


def get_cat(idx: int) -> None:
    try:
        response = requests.get(URL, timeout=10)
        if response.status_code == 200:
            print(response.status_code)
            write_to_disk(response.content, idx)
        else:
            print(f'Error to download {idx}, status code {response.status_code}')
    except Exception as e:
        print(f'Error downloading: {e}')


def write_to_disk(content: bytes, id: int):
    file_path = "{}/{}.png".format(OUT_PATH, id)
    with open(file_path, mode='wb') as f:
        f.write(content)


def get_all_cats(CATS_WE_WANT):
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [executor.submit(get_cat, i) for i in range(CATS_WE_WANT)]
        for future in concurrent.futures.as_completed(futures):
            try:
                future.result()
            except Exception as e:
                print(f'Exception occurred: {e}')

def main_threads(CATS_WE_WANT):
    start = time.time()
    get_all_cats(CATS_WE_WANT)
    print('All cats have been downloaded.')
    end = time.time() - start
    print(end)
    return end


if __name__ == '__main__':
    main_threads(CATS_WE_WANT)
