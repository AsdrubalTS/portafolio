import tempfile

from django.test import TestCase, override_settings

from .factories import crear_categoria, crear_proyecto


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class ProyectoModelTests(TestCase):
    def test_lista_tecnologias_limpia_espacios_y_vacios(self):
        proyecto = crear_proyecto(crear_categoria(), tecnologias=" Python, Django ,, SQL ")

        self.assertEqual(proyecto.lista_tecnologias, ["Python", "Django", "SQL"])

    def test_str_devuelve_el_titulo(self):
        proyecto = crear_proyecto(crear_categoria(), titulo="Dashboard de ventas")

        self.assertEqual(str(proyecto), "Dashboard de ventas")
