import tempfile

from django.test import TestCase, override_settings

from apps.proyectos.selectors import categorias_con_proyectos, proyectos_publicados

from .factories import crear_categoria, crear_proyecto


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class SelectorsTests(TestCase):
    def test_proyectos_publicados_excluye_borradores(self):
        categoria = crear_categoria()
        publicado = crear_proyecto(categoria, titulo="Publicado")
        crear_proyecto(categoria, titulo="Borrador", publicado=False)

        self.assertQuerySetEqual(proyectos_publicados(), [publicado])

    def test_categorias_con_proyectos_omite_categorias_sin_publicados(self):
        con_proyectos = crear_categoria("Datos", "datos")
        solo_borrador = crear_categoria("Web", "web")
        crear_categoria("Vacia", "vacia")
        crear_proyecto(con_proyectos, titulo="Analisis")
        crear_proyecto(solo_borrador, titulo="Borrador", publicado=False)

        self.assertQuerySetEqual(categorias_con_proyectos(), [con_proyectos])
