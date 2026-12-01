"""Configuración para producción (Vercel). Todo valor sensible llega por variables de entorno."""

import os
from typing import Any

from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa: F403
from .base import MIDDLEWARE

# Variables que Vercel define en cada despliegue (dominio de producción y de vista previa).
VARIABLES_HOST_VERCEL = ("VERCEL_PROJECT_PRODUCTION_URL", "VERCEL_BRANCH_URL", "VERCEL_URL")


def _env_obligatoria(nombre: str) -> str:
    valor = os.environ.get(nombre)
    if not valor:
        raise ImproperlyConfigured(f"Falta la variable de entorno {nombre}.")
    return valor


def _env_lista(nombre: str) -> list[str]:
    return [valor.strip() for valor in os.environ.get(nombre, "").split(",") if valor.strip()]


def _hosts_permitidos() -> list[str]:
    """Dominios propios (DJANGO_ALLOWED_HOSTS) más los que asigna Vercel."""
    hosts = _env_lista("DJANGO_ALLOWED_HOSTS")
    hosts += [os.environ[nombre] for nombre in VARIABLES_HOST_VERCEL if os.environ.get(nombre)]
    if not hosts:
        raise ImproperlyConfigured("Define DJANGO_ALLOWED_HOSTS o despliega en Vercel.")
    return list(dict.fromkeys(hosts))


def _storage_media() -> dict[str, Any]:
    """Archivos subidos (imágenes de proyectos) en un bucket compatible con S3.

    Vercel no conserva archivos en disco, así que sin MEDIA_BUCKET no se pueden subir imágenes.
    """
    bucket = os.environ.get("MEDIA_BUCKET")
    if not bucket:
        return {"BACKEND": "django.core.files.storage.FileSystemStorage"}

    dominio_publico = os.environ.get("MEDIA_CUSTOM_DOMAIN") or None
    return {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "bucket_name": bucket,
            "access_key": _env_obligatoria("MEDIA_ACCESS_KEY_ID"),
            "secret_key": _env_obligatoria("MEDIA_SECRET_ACCESS_KEY"),
            "endpoint_url": os.environ.get("MEDIA_ENDPOINT_URL") or None,
            "region_name": os.environ.get("MEDIA_REGION") or None,
            "location": "media",
            "file_overwrite": False,
            # Con dominio público las URLs son directas; si no, se firman temporalmente.
            "custom_domain": dominio_publico,
            "querystring_auth": dominio_publico is None,
        },
    }


def _mailer_smtp() -> dict[str, Any]:
    """SMTP para el formulario de contacto (p. ej. Gmail con contraseña de aplicación)."""
    return {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": _env_obligatoria("EMAIL_HOST"),
            "port": int(os.environ.get("EMAIL_PORT", "587")),
            "username": _env_obligatoria("EMAIL_HOST_USER"),
            "password": _env_obligatoria("EMAIL_HOST_PASSWORD"),
            "use_tls": True,
            "timeout": 10,
        },
    }


DEBUG = False

SECRET_KEY = _env_obligatoria("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = _hosts_permitidos()
CSRF_TRUSTED_ORIGINS = [f"https://{host}" for host in ALLOWED_HOSTS]

# En producción la base de datos es obligatoria: SQLite no persiste en Vercel.
_env_obligatoria("DATABASE_URL")

# Vercel sirve los estáticos desde su CDN; WhiteNoise cubre `vercel dev` y otros servidores.
MIDDLEWARE = [
    MIDDLEWARE[0],
    "whitenoise.middleware.WhiteNoiseMiddleware",
    *MIDDLEWARE[1:],
]
STORAGES = {
    "default": _storage_media(),
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

MAILERS = {"default": _mailer_smtp()}

# Con DEBUG=False Django no imprime los errores; así aparecen en los logs de Vercel.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "WARNING"},
}

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 60 * 60 * 24 * 30
SECURE_CONTENT_TYPE_NOSNIFF = True
