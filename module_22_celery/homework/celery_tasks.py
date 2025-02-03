"""
В этом файле будут Celery-задачи
"""
import os

from celery import Celery, group
from image import blur_image

app = Celery(
    'celery_tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

@app.task()
def blur_single_img(image_path):
    return blur_image(image_path)

@app.task
def blur_img_celery(image_paths):
    task_group = group(blur_single_img.s(image_path) for image_path in image_paths)
    result = task_group.apply_async()
    return result