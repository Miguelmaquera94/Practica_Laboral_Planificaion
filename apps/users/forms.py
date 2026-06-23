from django import forms
from django.contrib.auth.models import Permission
from .models import User


class UserPermissionForm(forms.ModelForm):

    user_permissions = forms.ModelMultipleChoiceField(

        queryset=Permission.objects.filter(
            codename__in=[
                "can_view_files",
                "can_upload_files",
                "can_use_chat",
                "can_manage_system",
            ]
        ),

        required=False,

        widget=forms.CheckboxSelectMultiple
    )

    class Meta:

        model = User

        fields = [
            "user_permissions"
        ]