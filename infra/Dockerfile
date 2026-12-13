FROM mcr.microsoft.com/playwright/python:v1.47.0-jammy

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY tests ./tests
ENV PYTHONPATH=/app/src PYTHONUNBUFFERED=1

CMD ["python", "-m", "rpa_boletos.main"]
