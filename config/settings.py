"""
Django settings for the Laravel Cloud "hello world" showcase.

Everything that differs between local dev and a deployed environment is read
from environment variables with sane local fallbacks, so the same code runs
in both places without edits.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def env_bool(name: str, default: bool) -> bool:
    """Parse a boolean from an env var ("1", "true", "yes" are truthy)."""
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


# SECURITY: in production always inject SECRET_KEY via the environment. The
# fallback exists only so the app boots for local development.
SECRET_KEY = os.environ.get(
    "SECRET_KEY", "dev-only-insecure-key-change-me-in-production"
)

# Default to DEBUG=False so a misconfigured deploy fails safe, not open.
DEBUG = env_bool("DEBUG", False)

# On Laravel Cloud the app is reached via a platform-assigned hostname, so we
# accept whatever ALLOWED_HOSTS is set to (comma-separated), defaulting to "*".
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "*").split(",")

# Trust the forwarded proto so DRF/Django build correct absolute URLs behind
# the platform's TLS-terminating proxy.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Lean app set. `auth` + `contenttypes` are required because Django REST
# Framework references `AnonymousUser` to populate `request.user`; they can't
# be dropped even though this app has no models of its own. We deliberately
# omit `admin` and `sessions`.
INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "rest_framework",
    "drf_spectacular",
    "hello",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # WhiteNoise serves the Swagger UI / ReDoc / staticfiles assets directly
    # from the app process, so no separate static host is needed on Cloud.
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": []},
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# No persistent database is used. The greeting data lives in an in-memory
# store, and none of the views query the ORM — so we point Django at an
# in-memory SQLite that is never actually opened. This satisfies the framework
# (and DRF) without any file, connection, or migration step on deploy.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# --- Django REST Framework + drf-spectacular ---------------------------------
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    # Open showcase: no authentication required.
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Hello from Laravel Cloud",
    "DESCRIPTION": (
        "A small but complete Django REST Framework service that says hello "
        "from Laravel Cloud and showcases auto-generated OpenAPI docs."
    ),
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}
