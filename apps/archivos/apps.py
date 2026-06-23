from django.apps import AppConfig

class ArchivosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.archivos'   # 👈 CORREGIDO

    def ready(self):
        import apps.archivos.signals   # 👈 CORREGIDO