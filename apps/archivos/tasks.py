# tasks.py

from celery import shared_task

import os
import mimetypes
import requests
import hashlib

from django.conf import settings
from django.apps import apps


# =========================================
# FUNCIÓN GENERAL PARA ENVIAR ARCHIVOS
# =========================================
def enviar_archivo(
    url,
    accion,
    archivo_path,
    django_id,
    hash_md5
):

    nombre = os.path.basename(
        archivo_path
    )

    mime, _ = mimetypes.guess_type(
        archivo_path
    )

    mime = mime or "application/octet-stream"

    with open(archivo_path, "rb") as f:

        files = {
            "file": (
                nombre,
                f,
                mime
            )
        }

        data = {
            "id": str(django_id),
            "hash_md5": hash_md5,
            "accion": accion
        }

        response = requests.post(
            url,
            files=files,
            data=data,
            timeout=60
        )

    # =====================================
    # SI N8N RESPONDE ERROR
    # =====================================
    if response.status_code >= 400:

        raise Exception(
            f"Error n8n {response.status_code}"
        )

    print(
        f"{accion.upper()}:",
        response.status_code
    )


# =========================================
# CREATE
# =========================================
@shared_task(
    bind=True,
    max_retries=10
)
def enviar_a_n8n_task(
    self,
    archivo_path,
    django_id,
    hash_md5
):

    try:

        # =====================================
        # SIMULACIÓN DE FALLA
        # SOLO PARA PRUEBAS
        # =====================================
        if self.request.retries < 3:

            raise Exception(
                "SERVIDOR CAIDO"
            )

        # =====================================
        # ENVÍA ARCHIVO A N8N
        # =====================================
        enviar_archivo(
            settings.N8N_UPLOAD_URL,
            "create",
            archivo_path,
            django_id,
            hash_md5
        )

        # =====================================
        # MARCA COMO SUBIDO
        # =====================================
        Archivo = apps.get_model(
            "archivos",
            "Archivo"
        )

        Archivo.objects.filter(
            id=django_id
        ).update(
            n8n_load=True
        )

        print(
            "ARCHIVO SUBIDO CORRECTAMENTE"
        )

    except Exception as e:

        # =====================================
        # MARCA COMO PENDIENTE
        # =====================================
        Archivo = apps.get_model(
            "archivos",
            "Archivo"
        )

        Archivo.objects.filter(
            id=django_id
        ).update(
            n8n_load=False
        )

        print(
            "REINTENTANDO CREATE..."
        )

        raise self.retry(
            countdown=30,
            exc=e
        )


# =========================================
# UPDATE
# =========================================
@shared_task(
    bind=True,
    max_retries=10
)
def actualizar_n8n_task(
    self,
    archivo_path,
    django_id,
    hash_md5
):

    try:

        enviar_archivo(
            settings.N8N_UPDATE_URL,
            "update",
            archivo_path,
            django_id,
            hash_md5
        )

        # =====================================
        # MARCA COMO ACTUALIZADO
        # =====================================
        Archivo = apps.get_model(
            "archivos",
            "Archivo"
        )

        Archivo.objects.filter(
            id=django_id
        ).update(
            n8n_load=True
        )

        print(
            "ARCHIVO ACTUALIZADO"
        )

    except Exception as e:

        # =====================================
        # MARCA COMO PENDIENTE
        # =====================================
        Archivo = apps.get_model(
            "archivos",
            "Archivo"
        )

        Archivo.objects.filter(
            id=django_id
        ).update(
            n8n_load=False
        )

        print(
            "REINTENTANDO UPDATE..."
        )

        raise self.retry(
            countdown=30,
            exc=e
        )


# =========================================
# CARGA TARDÍA
# RECUPERA ARCHIVOS PENDIENTES
# =========================================
@shared_task
def carga_tardia():

    Archivo = apps.get_model(
        "archivos",
        "Archivo"
    )

    faltantes = Archivo.objects.filter(
        n8n_load=False
    )

    print(
        "ARCHIVOS PENDIENTES:",
        faltantes.count()
    )

    for archivo in faltantes:

        if archivo.archivo_pdf:

            # ================================
            # RECALCULA HASH MD5
            # ================================
            with open(
                archivo.archivo_pdf.path,
                "rb"
            ) as f:

                hash_md5 = hashlib.md5(
                    f.read()
                ).hexdigest()

            # ================================
            # REENVÍA ARCHIVO
            # ================================
            enviar_a_n8n_task.delay(
                archivo.archivo_pdf.path,
                archivo.id,
                hash_md5
            )

    return True