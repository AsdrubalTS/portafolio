import importlib
from types import SimpleNamespace
from unittest import mock

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

ENTORNO_MINIMO = {
    "DJANGO_SECRET_KEY": "clave-de-prueba",
    "DATABASE_URL": "sqlite:///:memory:",
    "VERCEL_URL": "portafolio-abc123.vercel.app",
    "EMAIL_HOST": "smtp.gmail.com",
    "EMAIL_HOST_USER": "yo@gmail.com",
    "EMAIL_HOST_PASSWORD": "clave-de-aplicacion",
}


def cargar_produccion(**entorno: str) -> SimpleNamespace:
    """Vuelve a importar config.settings.production con el entorno indicado.

    Devuelve una copia de sus valores, porque cada recarga modifica el mismo módulo.
    """
    with mock.patch.dict("os.environ", entorno, clear=True):
        import config.settings.production as produccion

        return SimpleNamespace(**vars(importlib.reload(produccion)))


class SettingsProduccionTests(SimpleTestCase):
    def test_agrega_los_dominios_de_vercel(self):
        produccion = cargar_produccion(**ENTORNO_MINIMO, DJANGO_ALLOWED_HOSTS="midominio.com")

        self.assertEqual(
            produccion.ALLOWED_HOSTS, ["midominio.com", "portafolio-abc123.vercel.app"]
        )
        self.assertIn("https://midominio.com", produccion.CSRF_TRUSTED_ORIGINS)

    def test_exige_base_de_datos(self):
        entorno = {k: v for k, v in ENTORNO_MINIMO.items() if k != "DATABASE_URL"}

        with self.assertRaises(ImproperlyConfigured):
            cargar_produccion(**entorno)

    def test_sin_bucket_usa_disco_y_con_bucket_usa_s3(self):
        sin_bucket = cargar_produccion(**ENTORNO_MINIMO)
        con_bucket = cargar_produccion(
            **ENTORNO_MINIMO,
            MEDIA_BUCKET="portafolio",
            MEDIA_ACCESS_KEY_ID="id",
            MEDIA_SECRET_ACCESS_KEY="secreto",
        )

        self.assertIn("FileSystemStorage", sin_bucket.STORAGES["default"]["BACKEND"])
        media_s3 = con_bucket.STORAGES["default"]
        self.assertEqual(media_s3["BACKEND"], "storages.backends.s3.S3Storage")
        self.assertTrue(media_s3["OPTIONS"]["querystring_auth"])

    def test_configura_smtp(self):
        produccion = cargar_produccion(**ENTORNO_MINIMO)

        mailer = produccion.MAILERS["default"]
        self.assertIn("smtp", mailer["BACKEND"])
        self.assertEqual(mailer["OPTIONS"]["username"], "yo@gmail.com")

    def test_exige_credenciales_smtp(self):
        entorno = {k: v for k, v in ENTORNO_MINIMO.items() if k != "EMAIL_HOST_PASSWORD"}

        with self.assertRaises(ImproperlyConfigured):
            cargar_produccion(**entorno)
