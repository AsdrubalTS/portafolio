from django.contrib import messages
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.views.generic import FormView

from apps.core.views import LANDING_TEMPLATE, contexto_landing

from .forms import ContactoForm
from .services import MensajeContacto, enviar_mensaje_contacto


class ContactoView(FormView):
    """Recibe el formulario de la landing. Solo acepta POST."""

    form_class = ContactoForm
    http_method_names = ["post"]

    def form_valid(self, form: ContactoForm) -> HttpResponse:
        enviar_mensaje_contacto(MensajeContacto(**form.cleaned_data))
        messages.success(self.request, "¡Gracias! Tu mensaje fue enviado. Te responderé pronto.")
        return HttpResponseRedirect(f"{reverse('core:landing')}#contact")

    def form_invalid(self, form: ContactoForm) -> HttpResponse:
        # Se vuelve a mostrar la landing con los errores del formulario.
        return render(self.request, LANDING_TEMPLATE, contexto_landing(form), status=200)
