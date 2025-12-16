FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONOPTIMIZE=2 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    DJANGO_SETTINGS_MODULE=scientific_system.settings.production

RUN apt-get update && apt-get install -y build-essential libpq-dev python3-dev

COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY . /app
WORKDIR /app

CMD ["gunicorn", "-w", "4", "--bind", ":8000", "scientific_system.wsgi"]