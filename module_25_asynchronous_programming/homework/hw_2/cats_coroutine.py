import asyncio
import time
from pathlib import Path

import aiohttp
import aiofiles

URL = 'https://cataas.com/cat'
CATS_WE_WANT = 10
OUT_PATH = Path(__file__).parent / 'cats_coroutines'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()

async def get_cat(client: aiohttp.ClientSession, idx: int) -> bytes:
    async with client.get(URL) as response:
        print(response.status)
        result = await response.read()
        await write_to_disk(result, idx)


async def write_to_disk(content: bytes, id: int):
    file_path = "{}/{}.png".format(OUT_PATH, id)
    async with aiofiles.open(file_path, mode='wb') as f:
        await f.write(content)


async def get_all_cats(CATS_WE_WANT):

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(40)) as client:
        tasks = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*tasks)


def main_coroutines(CATS_WE_WANT):
    start = time.time()
    res = asyncio.run(get_all_cats(CATS_WE_WANT))
    print(len(res))
    end = time.time() - start
    print(end)
    return end


if __name__ == '__main__':
    main_coroutines(CATS_WE_WANT)
