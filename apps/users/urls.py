from django.urls import path
from . import views

urlpatterns = [

    path(
        "configuracion/",
        views.configuracion,
        name="configuracion"
    ),

    path(
        "configuracion/usuarios/<int:id>/",
        views.editar_permisos,
        name="editar_permisos"
    ),

]