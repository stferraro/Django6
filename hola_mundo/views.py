from django.http import HttpRequest, HttpResponse

from drf_spectacular.utils import extend_schema
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response


def hola_web(request: HttpRequest) -> HttpResponse:
    """Vista clásica HTML para verificar el arranque de Django 6."""
    return HttpResponse(
        "<h1>¡Hola Mundo desde Django 6!</h1>"
        "<p>Visita <a href='/api/scalar/'>/api/scalar/</a> o "
        "<a href='/api/swagger/'>/api/swagger/</a> para ver la documentación.</p>"
    )


class SaludoOutputSerializer(serializers.Serializer):
    mensaje = serializers.CharField()
    framework = serializers.CharField()
    tema = serializers.CharField()


@extend_schema(
    tags=["01 - Hola Mundo"],
    summary="Obtener saludo inicial en JSON",
    description="Primer endpoint documentado del repositorio de estudio Django 6.",
    responses={200: SaludoOutputSerializer},
)
@api_view(["GET"])
def hola_api(request: Request) -> Response:
    """Retorna un objeto JSON validado y documentado en OpenAPI 3."""
    datos = {
        "mensaje": "¡Hola Mundo desde la API!",
        "framework": "Django 6.1 + Python 3.13 + uv",
        "tema": "01 - Introducción y Configuración",
    }
    return Response(datos)
