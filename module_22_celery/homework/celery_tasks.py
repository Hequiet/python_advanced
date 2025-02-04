"""
В этом файле будут Celery-задачи
"""
import random
import time
from datetime import datetime

from celery import Celery
from image import blur_image
from celery.schedules import crontab
from mail import send_email
from models import session, Email

app = Celery(
    'celery_tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)


@app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(crontab(hour='10', minute='12', day_of_week='mon'), send_mail.s())
    return 'Success'


@app.task()
def blur_single_img(image_path):
    time.sleep(random.randint(5, 15))
    # таймер для наглядности очереди выполнения задач
    return blur_image(image_path)


@app.task()
def send_mail():
    emails = session.query(Email.email).all()
    for email in emails:
        result, = email
        send_email(order_id=str(datetime.now()), receiver=result, filename='./blur_img/blur_1357483131_145369265.png')
