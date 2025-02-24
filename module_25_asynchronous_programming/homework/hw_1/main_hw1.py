import asyncio
import time
from asyncio import to_thread
from pathlib import Path

import aiohttp
import aiofiles

URL = 'https://cataas.com/cat'
CATS_WE_WANT = 10
OUT_PATH = Path(__file__).parent / 'cats'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()

async def get_cat(client: aiohttp.ClientSession, idx: int) -> bytes:
    async with client.get(URL) as response:
        print(response.status)
        result = await response.read()
        await asyncio.to_thread(write_to_disk, result, idx)


def write_to_disk(content: bytes, id: int):
    file_path = "{}/{}.png".format(OUT_PATH, id)
    print(f'Начало записи {id}')
    with open(file_path, mode='wb') as f:
        f.write(content)
        time.sleep(2)  #Просто для проверки, что все работает асинхронно
        print(f'Конец записи {id}')


async def get_all_cats(CATS_WE_WANT):

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*tasks)


def main_hw1(CATS_WE_WANT):
    start = time.time()
    res = asyncio.run(get_all_cats(CATS_WE_WANT))
    print(len(res))
    end = time.time() - start
    print(end)
    return end

if __name__ == '__main__':
    main_hw1(CATS_WE_WANT)
