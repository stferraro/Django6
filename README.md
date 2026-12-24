# Django6

Serie de ejercicios y prácticas con **Django 6.1**, organizados en una app por tema de estudio.
Cada tema expone vistas HTML y endpoints REST documentados con OpenAPI 3.

## Stack

| Herramienta | Uso |
|---|---|
| Python 3.13 | Lenguaje |
| Django 6.1 | Framework web |
| Django REST Framework | APIs REST |
| drf-spectacular | Generación del esquema OpenAPI 3 |
| django-scalar / Swagger UI | Visores interactivos de la documentación |
| uv | Gestión de dependencias y entorno virtual |
| Ruff | Linter y formateador |
| mypy + django-stubs / drf-stubs | Chequeo de tipos |
| pre-commit | Checks automáticos antes de cada commit |
| graphify | Grafo de conocimiento del código (opcional) |

## Requisitos

- [uv](https://docs.astral.sh/uv/) instalado (descarga Python 3.13 automáticamente si hace falta)

## Puesta en marcha

```bash
git clone <url-del-repo>
cd Django6

uv sync                              # crea .venv e instala dependencias (incluye las de dev)
uv run pre-commit install            # activa los hooks de git
uv run python manage.py migrate      # crea la base de datos SQLite local
uv run python manage.py runserver
```

Abre <http://127.0.0.1:8000/>.

## Rutas disponibles

| Ruta | Descripción |
|---|---|
| `/` | Hola Mundo en HTML |
| `/api/hola/` | Hola Mundo en JSON |
| `/api/schema/` | Esquema OpenAPI 3 |
| `/api/scalar/` | Documentación interactiva con Scalar |
| `/api/swagger/` | Documentación interactiva con Swagger UI |
| `/admin/` | Panel de administración de Django |

Para entrar al admin: `uv run python manage.py createsuperuser`.

## Estructura

```
Django6/
├── config/          # Proyecto Django: settings, urls, wsgi/asgi
├── hola_mundo/      # Tema 01 - Introducción y configuración
├── manage.py
├── pyproject.toml   # Dependencias y config de Ruff / mypy
└── uv.lock          # Versiones exactas (se versiona)
```

### Temas

| # | App | Contenido |
|---|---|---|
| 01 | [`hola_mundo`](hola_mundo/) | Vista HTML, primer endpoint DRF y documentación OpenAPI |

### Agregar un tema nuevo

```bash
uv run python manage.py startapp <nombre_tema>
```

1. Agregar la app a `INSTALLED_APPS` en [`config/settings.py`](config/settings.py).
2. Crear `<nombre_tema>/urls.py` e incluirlo en [`config/urls.py`](config/urls.py).
3. Etiquetar sus endpoints con `@extend_schema(tags=["NN - Tema"])` para agruparlos en la documentación.
4. Sumar una fila a la tabla de temas de arriba.

## Calidad de código

```bash
uv run ruff check --fix .            # lint
uv run ruff format .                 # formato
uv run mypy .                        # tipos
uv run pre-commit run --all-files    # todos los hooks
uv run python manage.py test         # tests
```

Los hooks de [`.pre-commit-config.yaml`](.pre-commit-config.yaml) corren en cada commit:
checks generales del repo, `uv-lock`, `django-upgrade` (target 6.1), Ruff y mypy.

## Grafo del código (opcional)

Si tienes [graphify](https://pypi.org/project/graphifyy/) instalado:

```bash
graphify update .                  # reconstruye el grafo (sin LLM)
open graphify-out/graph.html       # verlo en el navegador
graphify export obsidian           # exportarlo como bóveda de Obsidian
```

La carpeta `graphify-out/` no se versiona.

## Licencia

[LGPL-2.1](LICENSE)
