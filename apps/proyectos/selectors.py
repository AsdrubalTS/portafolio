"""Consultas de lectura de proyectos. Las vistas usan estas funciones en vez del ORM directo."""

from django.db.models import Exists, OuterRef, QuerySet

from .models import Categoria, Proyecto


def proyectos_publicados() -> QuerySet[Proyecto]:
    return Proyecto.objects.publicados().select_related("categoria")


def categorias_con_proyectos() -> QuerySet[Categoria]:
    """Solo categorías con al menos un proyecto publicado (evita filtros vacíos)."""
    hay_publicados = Proyecto.objects.publicados().filter(categoria=OuterRef("pk"))
    return Categoria.objects.filter(Exists(hay_publicados))
