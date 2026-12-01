"""Vista de la landing page (una sola página con todas las secciones)."""

from typing import Any

from django.views.generic import TemplateView

from apps.contacto.forms import ContactoForm
from apps.proyectos.selectors import categorias_con_proyectos, proyectos_publicados

from .perfil import PERFIL

LANDING_TEMPLATE = "landing/index.html"


def contexto_landing(form_contacto: ContactoForm | None = None) -> dict[str, Any]:
    """Datos que necesita la landing. Se reutiliza al re-mostrar el formulario con errores."""
    return {
        "perfil": PERFIL,
        "proyectos": proyectos_publicados(),
        "categorias": categorias_con_proyectos(),
        "form_contacto": form_contacto or ContactoForm(),
    }


class LandingView(TemplateView):
    template_name = LANDING_TEMPLATE

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        return super().get_context_data(**kwargs) | contexto_landing()
