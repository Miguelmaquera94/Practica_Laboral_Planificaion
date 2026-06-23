from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required

from .forms import UserPermissionForm
from .models import User
from apps.archivos.models import Archivo


@login_required
@permission_required(
    "users.can_manage_system",
    raise_exception=True
)
def configuracion(request):

    total_usuarios = User.objects.count()

    total_archivos = Archivo.objects.count()

    usuarios = User.objects.all()

    context = {

        "total_usuarios": total_usuarios,

        "total_archivos": total_archivos,

        "usuarios": usuarios,

    }

    return render(
        request,
        "users/configuracion.html",
        context
    )


@login_required
@permission_required(
    "users.can_manage_system",
    raise_exception=True
)
def editar_permisos(request, id):

    usuario = get_object_or_404(
        User,
        id=id
    )

    form = UserPermissionForm(
        request.POST or None,
        instance=usuario
    )

    if request.method == "POST":

        if form.is_valid():

            form.save()

            return redirect(
                "configuracion"
            )

    return render(
        request,
        "users/editar_permisos.html",
        {
            "usuario": usuario,
            "form": form
        }
    )