"""
В этом файле будут Celery-задачи
"""
import os
import random
import time

from celery import Celery, group
from image import blur_image

app = Celery(
    'celery_tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)


@app.task()
def blur_single_img(image_path):
    # time.sleep(random.randint(5, 15))
    # таймер для наглядности очереди выполнения задач
    return blur_image(image_path)
