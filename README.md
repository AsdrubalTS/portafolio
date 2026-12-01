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
requirements.txt     Dependencias de producción (las instala Vercel)
requirements-dev.txt Producción + herramientas de desarrollo (Ruff)
```

Convenciones:
- Las vistas no consultan el ORM directamente: usan `selectors.py` (lectura) y `services.py` (acciones).
- Los estilos propios van en `static/css/custom.css`; `main.css` queda intacto para poder actualizar la plantilla.
- Cada app tiene sus pruebas en `tests/`.

## Ejecutar en local

```powershell
py -m venv .venv
.\.venv\Scripts\pip install -r requirements-dev.txt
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

## Despliegue en Vercel

Vercel detecta Django por `manage.py`, instala `requirements.txt`, ejecuta `collectstatic`
durante el build y sirve los estáticos desde su CDN. Como no conserva archivos en disco,
la base de datos y las imágenes viven en servicios externos:

| Necesidad | Servicio | Variables |
|---|---|---|
| Base de datos | PostgreSQL en [Neon](https://neon.tech) (integración desde Vercel > Storage) | `DATABASE_URL` |
| Imágenes de proyectos | Bucket compatible con S3 (Cloudflare R2, AWS S3...) | `MEDIA_*` |
| Formulario de contacto | SMTP (p. ej. Gmail con contraseña de aplicación) | `EMAIL_*` |

Pasos:

1. Importa el repositorio en Vercel (Add New > Project) sin cambiar la configuración del build.
2. En Storage, conecta una base de datos Neon: Vercel define `DATABASE_URL`.
3. En Settings > Environment Variables, agrega las variables de `.env.example`
   (como mínimo `DJANGO_SETTINGS_MODULE`, `DJANGO_SECRET_KEY` y las de `EMAIL_*`) y vuelve a desplegar.
4. Crea las tablas y el superusuario desde tu PC, apuntando a Neon:

   ```powershell
   $env:DATABASE_URL = "postgresql://...?sslmode=require"   # URL de Neon
   .\.venv\Scripts\python manage.py migrate
   .\.venv\Scripts\python manage.py createsuperuser
   Remove-Item Env:DATABASE_URL
   ```

Repite el paso 4 (solo `migrate`) cada vez que agregues migraciones. Los dominios
`*.vercel.app` se permiten automáticamente; para un dominio propio, agrégalo a
`DJANGO_ALLOWED_HOSTS`.
