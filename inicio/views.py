from django.shortcuts import render


def index(request):
    """Página principal del portafolio."""
    return render(request, "inicio/index.html")
