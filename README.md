# Hello from Laravel Cloud

A small but complete [Django](https://www.djangoproject.com/) +
[Django REST Framework](https://www.django-rest-framework.org/) service that
says **hello from Laravel Cloud** and showcases auto-generated **OpenAPI**
documentation via [drf-spectacular](https://drf-spectacular.readthedocs.io/).

## Endpoints

| Method | Path                       | Description                                   |
| ------ | -------------------------- | --------------------------------------------- |
| GET    | `/`                        | Welcome message ("Hello from Laravel Cloud")  |
| GET    | `/health`                  | Health check (used by the platform probe)     |
| GET    | `/api/v1/greetings`        | List all greetings (seeded)                   |
| POST   | `/api/v1/greetings`        | Create a greeting                             |
| GET    | `/api/v1/greetings/{id}`   | Get a greeting by id (404 if missing)         |
| GET    | `/api/docs/`               | Swagger UI (interactive OpenAPI docs)         |
| GET    | `/api/redoc/`              | ReDoc (alternative docs)                      |
| GET    | `/api/schema/`             | Raw OpenAPI 3 schema                          |

The request/response shapes are defined as DRF serializers in
[`hello/serializers.py`](hello/serializers.py), so they show up fully typed in
the OpenAPI schema and docs.

## Project structure

```
manage.py                  # Django CLI entrypoint
config/
├── settings.py            # env-driven settings (DEBUG, SECRET_KEY, ALLOWED_HOSTS)
├── urls.py                # routes: system + greetings + schema/docs
└── wsgi.py                # gunicorn target: config.wsgi
hello/
├── __init__.py            # __version__
├── views.py               # /, /health
├── greetings.py           # /api/v1/greetings ...
├── serializers.py         # DRF serializers (drive the OpenAPI schema)
└── store.py               # thread-safe in-memory greeting store
tests/test_app.py          # pytest + DRF APIClient
```

There is **no database**: greetings live in an in-memory store, so there are no
migrations to run on deploy.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py runserver
```

Open <http://127.0.0.1:8000> for the welcome message, or
<http://127.0.0.1:8000/api/docs/> for the interactive API docs.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Run with Docker

```bash
docker build -t django-hello-world .
docker run -p 8000:8000 django-hello-world
```

## Deployment

The app reads the port from `$PORT` (default `8000`) and serves its own static
assets via WhiteNoise. The start command is:

```bash
gunicorn config.wsgi --bind [::]:${PORT}
```

> **Why `--bind [::]`?** On IPv6 / dual-stack hosts (e.g. Laravel Cloud), the
> platform health probe connects to the pod's IPv6 address, while the in-pod
> proxy reaches the app over IPv4 loopback — the app must serve both. On Linux,
> binding `[::]` listens on **both** families (IPv4-mapped addresses included),
> whereas `0.0.0.0` is IPv4-only.

### Environment variables

| Variable        | Default                     | Notes                                        |
| --------------- | --------------------------- | -------------------------------------------- |
| `PORT`          | `8000`                      | Injected by the platform.                    |
| `SECRET_KEY`    | insecure dev fallback       | **Set a real value in production.**          |
| `DEBUG`         | `False`                     | Leave off in production.                      |
| `ALLOWED_HOSTS` | `*`                         | Comma-separated list of allowed hostnames.   |
