FROM python:3.12-slim

WORKDIR /code

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install dependencies first so this layer is cached between code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Collect static assets (Swagger UI / ReDoc) so WhiteNoise can serve them.
RUN python manage.py collectstatic --noinput

# Cloud platforms inject the port via $PORT; default to 8000 locally.
ENV PORT=8000
EXPOSE 8000

# Bind [::] for dual-stack: on Linux this accepts both IPv6 (the platform
# health probe) and IPv4-mapped connections (the in-pod proxy over loopback).
CMD ["sh", "-c", "gunicorn config.wsgi --bind [::]:${PORT}"]
