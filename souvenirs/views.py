from django.shortcuts import render, redirect, get_object_or_404
from souvenirs.models import Modelos_Souvenirs
from souvenirs.forms import Modelos_SouvenirsForm


def home (request):
    return render(request, "souvenirs/index.html")


def listar_souvenirs(request):
    nombre = request.GET.get("nombre")
    souvenirs_query = Modelos_Souvenirs.objects.all()
    if nombre:
        souvenirs_query = Modelos_Souvenirs.objects.filter(
            nombre__icontains = nombre
        )
    contexto = {
        "souvenirs": souvenirs_query
    }
    return render(request, "souvenirs/modelos_souvenirs.html", contexto)


def crear_souvenir(request):
    if request.method == "POST":
        form = Modelos_SouvenirsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("souvenirs_list")
    else:
        form = Modelos_SouvenirsForm()

    return render(request, "souvenirs/crear_souvenir.html", {"form": form})


def ver_souvenir(request, pk):
    souvenir = get_object_or_404(Modelos_Souvenirs, pk=pk)
    context = {
        "souvenir": souvenir
    }

    return render(request, "souvenirs/ver_souvenir.html", {
    "souvenir": souvenir
})
