from django.urls import path
from souvenirs.views import *



urlpatterns = [
    path("", home, name="home"),
    path("lista_souvenirs", listar_souvenirs, name="souvenirs_list"),
    path("crear_svn", crear_souvenir, name="crear_souvenir"),
    path("ver_souvenir/<int:pk>/", ver_souvenir, name="ver_souvenir"),
]
