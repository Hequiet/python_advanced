"""
В этом файле будут секретные данные

Для создания почтового сервиса воспользуйтесь следующими инструкциями

- Yandex: https://yandex.ru/support/mail/mail-clients/others.html
- Google: https://support.google.com/mail/answer/7126229?visit_id=638290915972666565-928115075
"""
import os

# https://yandex.ru/support/mail/mail-clients/others.html
from dotenv import load_dotenv

load_dotenv(dotenv_path='.env')

SMTP_USER = os.getenv("EMAIL", None)
SMTP_HOST = "smtp.yandex.com"
SMTP_PASSWORD = os.getenv("PASSWORD", None)
SMTP_PORT = 587
