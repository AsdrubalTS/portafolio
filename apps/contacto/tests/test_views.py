from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .test_forms import DATOS_VALIDOS


@override_settings(CONTACTO_EMAIL_DESTINO="yo@example.com")
class ContactoViewTests(TestCase):
    url = reverse("contacto:enviar")

    def test_envio_valido_manda_correo_y_redirige_a_contacto(self):
        respuesta = self.client.post(self.url, DATOS_VALIDOS)

        self.assertRedirects(respuesta, f"{reverse('core:landing')}#contact")
        self.assertEqual(len(mail.outbox), 1)
        correo = mail.outbox[0]
        self.assertEqual(correo.to, ["yo@example.com"])
        self.assertEqual(correo.reply_to, ["ana@example.com"])
        self.assertIn("Propuesta", correo.subject)

    def test_envio_valido_muestra_mensaje_de_exito(self):
        respuesta = self.client.post(self.url, DATOS_VALIDOS, follow=True)

        self.assertContains(respuesta, "Tu mensaje fue enviado")

    def test_envio_invalido_muestra_errores_sin_enviar(self):
        respuesta = self.client.post(self.url, {**DATOS_VALIDOS, "email": "mal"})

        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, "landing/index.html")
        self.assertContains(respuesta, "is-invalid")
        self.assertEqual(len(mail.outbox), 0)

    def test_get_no_permitido(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
