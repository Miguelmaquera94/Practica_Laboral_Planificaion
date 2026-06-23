from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.conf import settings
from .models import Chat
import requests

@login_required
def chat(request, pk=None):
    
    return render(
        request,
        "chatbot/chat.html",
        {
            "chats":Chat.objects.filter(user=request.user), 
            "chat":Chat.objects.get(id=pk) if pk else None
        }
    )
@login_required
def crear_chat(request):

    nuevo_chat = Chat.objects.create(
        user=request.user
    )

    return redirect(
        "chat_especifico",
        pk=nuevo_chat.id
    )

def n8n_chat_asincrono(request, id_chat, mensaje):

    try:
        respuesta = requests.post(
            settings.N8N_CHAT_URL,
            json={
                "id": id_chat,
                "pregunta": mensaje
            },
            timeout=60
        )

        try:
            data = respuesta.json()
        except:
            data = {"output": respuesta.text}

        return JsonResponse(data)

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)