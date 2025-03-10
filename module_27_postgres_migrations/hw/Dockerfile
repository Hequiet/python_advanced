# Базовый образ Python
FROM python:3.9-slim
RUN apt-get update && apt-get install -y iputils-ping
# Установка рабочей директории внутри контейнера
WORKDIR /app

# Копирование requirements.txt и установка зависимостей
COPY requirements.txt /app/requirements.txt
RUN python -m pip install --no-cache-dir -r /app/requirements.txt

# Копирование остальных файлов приложения
COPY . /app/

# Экспонирование порта, на котором работает Gunicorn
EXPOSE 5000

# Запуск Gunicorn с указанием количества рабочих процессов
CMD ["gunicorn", "-b", "0.0.0.0:5000", "--workers", "3", "app:app"]