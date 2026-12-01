from django.urls import path

from .views import ContactoView

app_name = "contacto"

urlpatterns = [
    path("enviar/", ContactoView.as_view(), name="enviar"),
]
