from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


class User(AbstractUser):

    name = models.CharField(max_length=100)

    ci_validator = RegexValidator(
        regex=r'^([0-9]{7,8})(-[A-Z0-9]{2})?$',
        message='La cédula debe tener 7 u 8 números, opcionalmente con sufijo.'
    )

    phone_validator = RegexValidator(
        regex=r'^\+?([0-9]{1,3})?([0-9]{8,10})$',
        message='Número inválido. Usa código de país + número.'
    )

    ci = models.CharField(
        max_length=15,
        validators=[ci_validator],
        unique=True
    )

    phone = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        validators=[phone_validator]
    )

    USERNAME_FIELD = 'username'

    REQUIRED_FIELDS = [
        'email',
        'name',
        'ci'
    ]

    def __str__(self):
        return self.username

    class Meta:

        verbose_name = "Usuario"

        verbose_name_plural = "Usuarios"

        permissions = [

            ("can_view_files", "Puede ver archivos"),

            ("can_upload_files", "Puede subir archivos"),

            ("can_edit_files", "Puede editar archivos"),

            ("can_delete_files", "Puede eliminar archivos"),

            ("can_use_chat", "Puede usar el chat"),

            ("can_manage_system", "Puede administrar configuraciones"),

        ]