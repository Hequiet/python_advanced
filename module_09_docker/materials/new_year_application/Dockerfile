FROM python:latest

RUN mkdir /app

COPY . /app

RUN python -m pip install -r /app/requirements.txt

WORKDIR /app

ENTRYPOINT ["python", "app.py"]
