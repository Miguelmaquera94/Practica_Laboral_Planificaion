# celery.py

import os

from celery import Celery
from datetime import timedelta


# =========================================
# CONFIG DJANGO
# =========================================
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'IA.settings'
)


# =========================================
# CREAR APP CELERY
# =========================================
app = Celery('IA')


# =========================================
# CARGAR CONFIGURACIÓN DESDE DJANGO
# =========================================
app.config_from_object(
    'django.conf:settings',
    namespace='CELERY'
)


# =========================================
# AUTO DESCUBRIR TASKS
# =========================================
app.autodiscover_tasks()


# =========================================
# TASK DEBUG
# =========================================
@app.task(bind=True, ignore_result=True)
def debug_task(self):

    print(f'Request: {self.request!r}')


# =========================================
# CELERY BEAT
# EJECUTA CARGA_TARDIA CADA 30 SEGUNDOS
# =========================================
app.conf.beat_schedule = {

    'carga_tardia': {

        'task': 'apps.archivos.tasks.carga_tardia',

        'schedule': timedelta(seconds=30),
    }
}