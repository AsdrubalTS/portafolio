"""Lógica de negocio del formulario de contacto, aislada de las vistas."""

from dataclasses import dataclass

from django.conf import settings
from django.core.mail import EmailMessage


@dataclass(frozen=True)
class MensajeContacto:
    nombre: str
    email: str
    asunto: str
    mensaje: str


def enviar_mensaje_contacto(datos: MensajeContacto) -> None:
    """Envía el mensaje al dueño del portafolio; al responder, la respuesta va al visitante."""
    correo = EmailMessage(
        subject=f"[Portafolio] {datos.asunto}",
        body=f"De: {datos.nombre} <{datos.email}>\n\n{datos.mensaje}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CONTACTO_EMAIL_DESTINO],
        reply_to=[datos.email],
    )
    correo.send()
