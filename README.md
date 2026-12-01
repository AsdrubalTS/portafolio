# Portafolio

Portafolio personal con mis proyectos personales y académicos como desarrollador
y analista de datos, construido con Python y [Django](https://www.djangoproject.com).
La landing usa la plantilla [SnapFolio](https://bootstrapmade.com/snapfolio-bootstrap-portfolio-template/)
de BootstrapMade (licencia gratuita: se mantiene el crédito en el pie de página).

## Estructura

```
config/              Configuración del proyecto
  settings/          base.py (común), development.py, production.py
apps/
  core/              Landing page (vista + datos del perfil en perfil.py)
  proyectos/         Modelos Categoria y Proyecto, admin y consultas (selectors.py)
  contacto/          Formulario, envío de correo (services.py) y vista POST
templates/           base.html, partials/ y landing/sections/ (una plantilla por sección)
static/              css/ (main.css de la plantilla + custom.css propio), js/, img/, vendor/
requirements/        base.txt, development.txt, production.txt
```

Convenciones:
- Las vistas no consultan el ORM directamente: usan `selectors.py` (lectura) y `services.py` (acciones).
- Los estilos propios van en `static/css/custom.css`; `main.css` queda intacto para poder actualizar la plantilla.
- Cada app tiene sus pruebas en `tests/`.

## Ejecutar en local

```powershell
py -m venv .venv
.\.venv\Scripts\pip install -r requirements/development.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py createsuperuser
.\.venv\Scripts\python manage.py runserver
```

Abre http://127.0.0.1:8000 para ver la landing y http://127.0.0.1:8000/admin para cargar proyectos.

## Personalizar

1. **Contenido del perfil** (datos personales, redes, estadísticas, habilidades, experiencia,
   educación y certificaciones): `apps/core/perfil.py`. Las plantillas solo leen esos datos.
2. **Foto**: reemplaza `static/img/profile/asdrubal-torres.webp`.
3. **Proyectos**: en `/admin`, crea categorías (son los filtros) y luego proyectos con imagen.
   Las imágenes subidas se guardan en `media/` (no se sube al repositorio).

En desarrollo, los mensajes del formulario de contacto se imprimen en la consola del servidor.

## Calidad

```powershell
.\.venv\Scripts\python manage.py test
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format .
```

## Producción

Instala `requirements/production.txt` (o `requirements.txt`) y define las variables de
`.env.example`, en especial `DJANGO_SETTINGS_MODULE=config.settings.production`,
`DJANGO_SECRET_KEY` y `DJANGO_ALLOWED_HOSTS`. Luego ejecuta `manage.py collectstatic`.
Para enviar correos reales, configura `MAILERS` en `config/settings/production.py` con tu proveedor SMTP.
