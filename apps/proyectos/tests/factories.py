"""Helpers para crear datos de prueba sin repetir código en cada test."""

from django.core.files.uploadedfile import SimpleUploadedFile

from apps.proyectos.models import Categoria, Proyecto

# GIF de 1x1 píxel: imagen válida mínima para el ImageField.
_GIF_1PX = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00"
    b"\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)


def crear_categoria(nombre: str = "Django", slug: str = "django") -> Categoria:
    return Categoria.objects.create(nombre=nombre, slug=slug)


def crear_proyecto(categoria: Categoria, titulo: str = "Proyecto", **extra) -> Proyecto:
    datos = {
        "slug": titulo.lower().replace(" ", "-"),
        "resumen": "Resumen del proyecto",
        "imagen": SimpleUploadedFile("img.gif", _GIF_1PX, content_type="image/gif"),
        **extra,
    }
    return Proyecto.objects.create(titulo=titulo, categoria=categoria, **datos)
