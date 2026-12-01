from django.test import SimpleTestCase

from apps.contacto.forms import ContactoForm

DATOS_VALIDOS = {
    "nombre": "Ana",
    "email": "ana@example.com",
    "asunto": "Propuesta",
    "mensaje": "Hola, me interesa tu trabajo.",
}


class ContactoFormTests(SimpleTestCase):
    def test_datos_validos(self):
        self.assertTrue(ContactoForm(data=DATOS_VALIDOS).is_valid())

    def test_email_invalido(self):
        form = ContactoForm(data={**DATOS_VALIDOS, "email": "no-es-un-correo"})

        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_campos_obligatorios(self):
        form = ContactoForm(data={})

        self.assertEqual(set(form.errors), {"nombre", "email", "asunto", "mensaje"})
