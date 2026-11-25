# Portafolio

Portafolio personal con mis proyectos personales y académicos como desarrollador
y analista de datos, construido con Python y [Django](https://www.djangoproject.com).

## Estructura

- `config/` — configuración del proyecto Django (settings, urls).
- `inicio/` — app con la página principal (`views.py`, `urls.py`, `templates/`).

## Ejecutar en local

```powershell
py -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py runserver
```

Luego abre http://127.0.0.1:8000 en el navegador.

## Pruebas

```powershell
.\.venv\Scripts\python manage.py test
```

## Variables de entorno (producción)

- `DJANGO_SECRET_KEY` — clave secreta (obligatoria fuera de desarrollo).
- `DJANGO_DEBUG` — `False` en producción.
