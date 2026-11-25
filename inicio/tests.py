from django.test import TestCase
from django.urls import reverse


class IndexViewTests(TestCase):
    def test_muestra_hola_mundo(self):
        respuesta = self.client.get(reverse("inicio:index"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "¡Hola Mundo!")
