from django.urls import path

from .views import hola_api, hola_web

app_name = "hola_mundo"

urlpatterns = [
    path("", hola_web, name="web"),
    path("api/hola/", hola_api, name="api"),
]
