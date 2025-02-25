import os
import re
from typing import Coroutine

from bs4 import BeautifulSoup
import asyncio
import aiohttp
import aiofiles

DEPTH: int = 3
URL: str = 'https://stroy-ka.ru'
VISIT_URL: set[str] = set()


def clear_output_file(file_name: str) -> None:
    """
    Удаляет файл если он существует
    """
    if os.path.exists(file_name):
        os.remove(file_name)


def check_link(base_url: str, link: str) -> bool:
    """
    Проверяет, является ли ссылка внешней и не начинается и она c base_url
    """
    return re.match(r'^https://', link) and not link.startswith(base_url)


async def write_to_file(link: str) -> None:
    """
    Асинхронно записывает ссылку в файл links.txt
    """
    file_path: str = 'links.txt'
    async with aiofiles.open(file_path, mode='a') as f:
        await f.write(link + '\n')


def find_link(base_url: str, result: bytes) -> set[str]:
    """
    Находит все внешние ссылки на странице
    """
    bs = BeautifulSoup(result, 'html.parser')
    links: set[str] = set()
    for tag in bs.find_all('a', href=True):
        href: str = tag['href'].strip()
        if check_link(base_url, href):
            links.add(href)
            print(f'Found external link: {href}')
    return links


async def get_response(client: aiohttp.ClientSession, url: str, current_iter: int = 1) -> None:
    """
    Выполняет GET-запрос к указанному URL и обрабатывает ответ
    """
    if current_iter > DEPTH or url in VISIT_URL:
        return
    VISIT_URL.add(url)
    print(f"Crawling {url} (Iteration: {current_iter})")
    async with client.get(url) as response:
        result: bytes = await response.read()
        base_url: str = url.split("//")[0] + "//" + url.split("/")[2]
        find_links: set[str] = find_link(base_url, result)
        for link in find_links:
            await write_to_file(link)
    tasks: list[Coroutine] = [get_response(client, url, current_iter + 1) for url in find_links]
    await asyncio.gather(*tasks)


async def crawler() -> None:
    """
    Запускает асинхронный краулер для заданного URL
    """
    async with aiohttp.ClientSession() as client:
        task:list[Coroutine] = [get_response(client, URL)]
        await asyncio.gather(*task)


def main():
    """
    Главная функция запуска краулера
    """
    clear_output_file('links.txt')
    asyncio.run(crawler())


if __name__ == '__main__':
    main()
