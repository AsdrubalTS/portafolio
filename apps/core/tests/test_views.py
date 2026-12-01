import tempfile

from django.test import TestCase, override_settings
from django.urls import reverse

from apps.core.perfil import PERFIL
from apps.proyectos.tests.factories import crear_categoria, crear_proyecto


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class LandingViewTests(TestCase):
    url = reverse("core:landing")

    def test_responde_con_la_plantilla_de_la_landing(self):
        respuesta = self.client.get(self.url)

        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, "landing/index.html")
        self.assertContains(respuesta, PERFIL.nombre)

    def test_muestra_secciones_del_perfil(self):
        respuesta = self.client.get(self.url)

        for puesto in PERFIL.experiencia:
            self.assertContains(respuesta, puesto.cargo)
        for grupo in PERFIL.habilidades:
            self.assertContains(respuesta, grupo.titulo)
        self.assertContains(respuesta, f'data-purecounter-end="{PERFIL.estadisticas[0].valor}"')

    def test_sin_proyectos_muestra_mensaje(self):
        respuesta = self.client.get(self.url)

        self.assertContains(respuesta, "Pronto publicaré aquí mis proyectos.")

    def test_muestra_proyectos_publicados_y_su_filtro(self):
        categoria = crear_categoria("Análisis de datos", "analisis-de-datos")
        crear_proyecto(categoria, titulo="Dashboard de ventas")
        crear_proyecto(categoria, titulo="Proyecto oculto", publicado=False)

        respuesta = self.client.get(self.url)

        self.assertContains(respuesta, "Dashboard de ventas")
        self.assertContains(respuesta, 'data-filter=".filter-analisis-de-datos"')
        self.assertNotContains(respuesta, "Proyecto oculto")
