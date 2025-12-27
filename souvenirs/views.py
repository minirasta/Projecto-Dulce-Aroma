from django.shortcuts import render
from souvenirs.models import Modelos_Souvenirs



def home (request):
    return render(request, "souvenirs/index.html")


def listar_souvenirs(request):
    souvenirs_query = Modelos_Souvenirs.objects.all()
    contexto = {
        "souvenirs": souvenirs_query
    }
    return render(request, "souvenirs/modelos_souvenirs.html", contexto)
