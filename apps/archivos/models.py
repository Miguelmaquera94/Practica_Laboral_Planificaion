from django.db import models
from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from pgvector.django import VectorField

import magic
import os


MAX_FILE_SIZE = 5 * 1024 * 1024

TIPOS_PERMITIDOS = [
    "application/pdf",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "text/plain"
]

EXTENSIONES_PERMITIDAS = ["pdf", "doc", "docx", "txt"]


def ruta_archivo(instance, filename):
    return f"documentos/{instance.user.id}/{filename}"


def validar_tamano(file):

    if file.size > MAX_FILE_SIZE:
        raise ValidationError("Máximo permitido 5MB")


def validar_tipo_real(file):

    file.seek(0)

    tipo = magic.from_buffer(
        file.read(4096),
        mime=True
    )

    file.seek(0)

    if tipo not in TIPOS_PERMITIDOS:
        raise ValidationError(f"Tipo no permitido: {tipo}")


class Archivo(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    nombre_archivo = models.CharField(max_length=255, blank=True)

    archivo_pdf = models.FileField(
        upload_to=ruta_archivo,
        validators=[
            FileExtensionValidator(EXTENSIONES_PERMITIDAS),
            validar_tamano,
            validar_tipo_real
        ]
    )

    n8n_load = models.BooleanField(
        default=False
    )

    fecha_subida = models.DateTimeField(
        auto_now_add=True
    )
    class Meta:
        ordering = ["-fecha_subida"]

        unique_together = [
            ("user", "nombre_archivo")
        ]

    def save(self, *args, **kwargs):

        if self.archivo_pdf:
            self.nombre_archivo = os.path.basename(self.archivo_pdf.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre_archivo


class N8NVectors(models.Model):

    id = models.UUIDField(primary_key=True)

    text = models.TextField(blank=True, null=True)

    metadata = models.JSONField(blank=True, null=True)

    embedding = VectorField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "n8n_vectors"