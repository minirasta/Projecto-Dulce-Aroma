from django.urls import path
from .views import *



urlpatterns = [
    path("", home, name="home"),
    path("lista_souvenirs/", listar_souvenirs, name="souvenirs_list"),
    path("souvenirs/crear/", crear_souvenir, name="crear_souvenir"),
    path("souvenirs/<int:pk>/", ver_souvenir, name="ver_souvenir"),
    path("clientes/", listar_clientes, name="clientes_list"),
    path("clientes/crear/", crear_cliente, name="crear_cliente"),

    path("carrito/", ver_carrito, name="ver_carrito"),
    path("carrito/agregar/<int:souvenir_id>/", agregar_al_carrito, name="agregar_carrito"),
    path("carrito/quitar/<int:souvenir_id>/", quitar_del_carrito, name="quitar_carrito"),
    path("checkout/", checkout, name="checkout"),
]

