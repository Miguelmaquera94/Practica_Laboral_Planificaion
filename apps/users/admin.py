from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User
from .forms import UserPermissionForm


@admin.register(User)
class MyUserAdmin(UserAdmin):

    form = UserPermissionForm

    fieldsets = UserAdmin.fieldsets + (
        (
            'Additional Information',
            {
                'fields': (
                    'name',
                    'ci',
                    'phone',
                )
            }
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            'Additional Information',
            {
                'fields': (
                    'name',
                    'ci',
                    'phone',
                )
            }
        ),
    )

    list_display = (
        'username',
        'email',
        'ci',
        'phone',
        'is_staff'
    )