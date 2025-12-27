from django.urls import path
from souvenirs.views import *



urlpatterns = [
    path("", home, name="home"),
    path("lista_souvenirs", listar_souvenirs, name="souvenirs_list"),
]
