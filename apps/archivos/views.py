from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

from .models import Archivo
from .forms import ArchivoForm


def inicio(request):

    return render(
        request,
        "archivos/inicio.html"
    )


@login_required
def lista_archivos(request):

    form = ArchivoForm()

    # =========================
    # SUBIR ARCHIVO SOLO SI TIENE PERMISO
    # =========================
    if request.method == "POST":

        if not request.user.has_perm("usuarios.can_view_files"):

            return redirect(
                "lista_archivos"
            )

        form = ArchivoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            archivo = form.save(
                commit=False
            )

            archivo.user = request.user

            archivo.save()

            return redirect(
                "lista_archivos"
            )

    # =========================
    # BUSCADOR
    # =========================
    busqueda = request.GET.get(
        "q"
    ) or ""

    # =========================
    # TODOS VEN TODO
    # =========================
    archivos = Archivo.objects.all()

    # =========================
    # FILTRO
    # =========================
    if busqueda:

        archivos = archivos.filter(
            nombre_archivo__icontains=busqueda
        )

    # =========================
    # PAGINADOR
    # =========================
    paginator = Paginator(
        archivos,
        5
    )

    page_number = request.GET.get(
        "page"
    )

    page_obj = paginator.get_page(
        page_number
    )

    # =========================
    # CONTEXTO
    # =========================
    context = {

        "form": form,

        "page_obj": page_obj,

        "busqueda": busqueda
    }

    return render(
        request,
        "archivos/lista.html",
        context
    )