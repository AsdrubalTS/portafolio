"""Modelos de los proyectos que se muestran en el portafolio."""

from django.db import models


class Categoria(models.Model):
    nombre = models.CharField("nombre", max_length=60, unique=True)
    slug = models.SlugField("slug", max_length=60, unique=True)
    orden = models.PositiveSmallIntegerField("orden", default=0)

    class Meta:
        ordering = ["orden", "nombre"]
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

    def __str__(self) -> str:
        return self.nombre


class ProyectoQuerySet(models.QuerySet):
    def publicados(self) -> "ProyectoQuerySet":
        return self.filter(publicado=True)


class Proyecto(models.Model):
    titulo = models.CharField("título", max_length=120)
    slug = models.SlugField("slug", max_length=120, unique=True)
    resumen = models.CharField("resumen", max_length=200)
    descripcion = models.TextField("descripción", blank=True)
    imagen = models.ImageField("imagen", upload_to="proyectos/")
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="proyectos",
        verbose_name="categoría",
    )
    tecnologias = models.CharField(
        "tecnologías",
        max_length=200,
        blank=True,
        help_text="Separadas por comas. Ej.: Python, Django, Pandas",
    )
    url_repositorio = models.URLField("URL del repositorio", blank=True)
    url_demo = models.URLField("URL de la demo", blank=True)
    destacado = models.BooleanField("destacado", default=False)
    publicado = models.BooleanField("publicado", default=True)
    orden = models.PositiveSmallIntegerField("orden", default=0)
    creado = models.DateTimeField("creado", auto_now_add=True)
    actualizado = models.DateTimeField("actualizado", auto_now=True)

    objects = ProyectoQuerySet.as_manager()

    class Meta:
        ordering = ["orden", "-creado"]
        verbose_name = "proyecto"
        verbose_name_plural = "proyectos"

    def __str__(self) -> str:
        return self.titulo

    @property
    def lista_tecnologias(self) -> list[str]:
        """Tecnologías como lista limpia, lista para mostrarse como etiquetas."""
        return [tec.strip() for tec in self.tecnologias.split(",") if tec.strip()]
