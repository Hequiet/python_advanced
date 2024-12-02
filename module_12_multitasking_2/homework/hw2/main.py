import re
import subprocess
import getpass
import shlex
from typing import Tuple, Generator, List, Match


# def process_count(username: str) -> int:
#     ps_command: str = f'ps -u {username} -o ppid='
#     wc_command: str = 'wc'
#     ps_command_list: List[str] = shlex.split(ps_command)
#     wc_command_list: List[str] = shlex.split(wc_command)
#     ps_proc = subprocess.Popen(ps_command_list, stdout=subprocess.PIPE)
#     wc_proc = subprocess.Popen(wc_command_list, stdin=ps_proc.stdout, stdout=subprocess.PIPE)
#     ps_proc.stdout.close()
#     out = wc_proc.communicate()
#     result: Match[str] = re.search(r'\d\d', str(out[0].split()[0]))
#     return int(result.group(0))
"""
Через pgrep мне понравилось больше, но я сначала сделал через попены. И что-то у меня походу все равно
считает не правильно. Больше получается, хотя вроде заголовков нет
"""
def process_count(username: str) -> int:
    command: str = f'pgrep -u {username} -c'
    command_list: List[str] = shlex.split(command)
    process = subprocess.run(command_list, capture_output=True)
    return int(process.stdout.decode())


def total_memory_usage(root_pid: int) -> Tuple[float, int]:
    command: str = f'ps --ppid {root_pid} -o %mem='
    command_list: List[str] = shlex.split(command)
    process = subprocess.run(command_list, capture_output=True)
    mem_list: Generator[float] = (float(x) for x in process.stdout.decode().splitlines())
    return sum(mem_list), root_pid


if __name__ == '__main__':
    count = process_count(getpass.getuser())
    print(f'Кол-во процессов пользователя составляет: {count - 1}')
    memory = total_memory_usage(1)
    print(f'Суммарное потребление памяти дерева процессов с корнем {memory[1]} равно: {round(memory[0], 2)}%')
