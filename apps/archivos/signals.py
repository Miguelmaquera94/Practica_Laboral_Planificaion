import hashlib

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Archivo, N8NVectors

from .tasks import (
    enviar_a_n8n_task,
    actualizar_n8n_task
)


@receiver(post_save, sender=Archivo)
def manejar_archivo(sender, instance, created, **kwargs):

    
    print("SIGNAL EJECUTADO")
    print("CREATED:", created)
    print("ID:", instance.id)
    archivo = instance.archivo_pdf

    if not archivo:
        return

    with open(archivo.path, "rb") as f:

        hash_md5 = hashlib.md5(
            f.read()
        ).hexdigest()

    task = (
        enviar_a_n8n_task
        if created
        else actualizar_n8n_task
    )

    task.delay(
        archivo.path,
        instance.id,
        hash_md5
    )


@receiver(post_delete, sender=Archivo)
def eliminar_embeddings(sender, instance, **kwargs):

    N8NVectors.objects.filter(
        metadata__id_django=instance.id
    ).delete()
