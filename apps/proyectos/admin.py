from django.contrib import admin

from .models import Categoria, Proyecto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nombre", "slug", "orden"]
    list_editable = ["orden"]
    prepopulated_fields = {"slug": ["nombre"]}
    search_fields = ["nombre"]


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "destacado", "publicado", "orden", "actualizado"]
    list_editable = ["destacado", "publicado", "orden"]
    list_filter = ["categoria", "publicado", "destacado"]
    search_fields = ["titulo", "resumen", "tecnologias"]
    prepopulated_fields = {"slug": ["titulo"]}
    list_select_related = ["categoria"]
