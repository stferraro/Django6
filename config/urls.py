from django.contrib import admin
from django.urls import include, path

from django_scalar import views as scalar_views
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    # Rutas de nuestras aplicaciones por tema
    path("", include("hola_mundo.urls")),
    # Esquema OpenAPI 3 (el contrato JSON/YAML)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # Visores interactivos de documentación
    path(
        "api/swagger/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path("api/scalar/", scalar_views.scalar_viewer, name="scalar-ui"),
]
