from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.chat,
        name="chat"
    ),

    path(
        "nuevo/",
        views.crear_chat,
        name="crear_chat"
    ),

    path(
        "<int:pk>/",
        views.chat,
        name="chat_especifico"
    ),

    path(
    "n8n-chat/<int:id_chat>/<str:mensaje>/",
    views.n8n_chat_asincrono,
    name="n8n_chat_asincrono"
    ),

]