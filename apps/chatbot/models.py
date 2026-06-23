from django.db import models
from django.conf import settings
from django.utils import timezone


class Chat(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='chats',
        verbose_name="Usuario"
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación"
    )
    def mensajes(self):
        return N8NChatHistories.objects.filter(session_id=self.id)

    class Meta:
        verbose_name = "Historial de Chat"
        verbose_name_plural = "Historiales de Chats"
        ordering = ['-fecha_creacion']

    def __str__(self):
        fecha_local = timezone.localtime(self.fecha_creacion)
        return f"Chat de {self.user.username} - {fecha_local.strftime('%d/%m/%Y %H:%M')}"
    
class N8NChatHistories(models.Model):
    session_id = models.CharField(max_length=255)
    message = models.JSONField()

    class Meta:
        managed = False
        db_table = 'n8n_chat_histories'
