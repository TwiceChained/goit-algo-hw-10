FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml poetry.lock ./
COPY src ./src

RUN pip install --no-cache-dir --upgrade pip

CMD ["python", "src/poetry_app/main.py"]
