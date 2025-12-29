from django.shortcuts import render, redirect, get_object_or_404
from .models import Modelos_Souvenirs, Cliente, Venta, DetalleVenta
from .forms import SouvenirForm, ClienteForm

def home(request):
    return render(request, "souvenirs/index.html")

def listar_souvenirs(request):
    souvenirs = Modelos_Souvenirs.objects.all()
    return render(request, "souvenirs/modelos_souvenirs.html", {
        "souvenirs": souvenirs
    })

def crear_souvenir(request):
    if request.method == "POST":
        form = SouvenirForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("souvenirs_list")
        else:
            print(form.errors)
    else:
        form = SouvenirForm()

    return render(request, "souvenirs/crear_souvenir.html", {"form": form})


def ver_souvenir(request, pk):
    souvenir = get_object_or_404(Modelos_Souvenirs, pk=pk)
    return render(request, "souvenirs/ver_souvenir.html", {
        "souvenir": souvenir
    })

def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("souvenirs:clientes_list")
    else:
        form = ClienteForm()

    return render(request, "clientes/crear_cliente.html", {"form": form})


def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, "clientes/listar_clientes.html", {
        "clientes": clientes
    })

def agregar_al_carrito(request, souvenir_id):
    carrito = request.session.get("carrito", {})
    souvenir = get_object_or_404(Modelos_Souvenirs, id=souvenir_id)

    souvenir_id = str(souvenir_id)
    cantidad_actual = carrito.get(souvenir_id, 0)

    if cantidad_actual < souvenir.nro_stock:
        carrito[souvenir_id] = cantidad_actual + 1
        request.session["carrito"] = carrito
        request.session.modified = True
    else:
        print("No hay stock suficiente")
    return redirect("souvenirs_list")

def quitar_del_carrito(request, souvenir_id):
    carrito = request.session.get("carrito", {})
    souvenir_id = str(souvenir_id)

    if souvenir_id in carrito:
        del carrito[souvenir_id]
        request.session["carrito"] = carrito
        request.session.modified = True

    return redirect("ver_carrito")

def ver_carrito(request):
    carrito = request.session.get("carrito", {})
    souvenirs = []

    for souvenir_id, cantidad in carrito.items():
        souvenir = get_object_or_404(Modelos_Souvenirs, id=souvenir_id)
        souvenirs.append({
            "souvenir": souvenir,
            "cantidad": cantidad
        })

    return render(request, "souvenirs/carrito.html", {
        "souvenirs": souvenirs
    })

def checkout(request):
    carrito = request.session.get("carrito", {})

    if not carrito:
        return redirect("souvenirs_list")

    cliente, _ = Cliente.objects.get_or_create(
        email="cliente@demo.com",
        defaults={"nombre": "Cliente Demo", "telefono": "000"}
    )

    venta = Venta.objects.create(cliente=cliente)

    for souvenir_id, cantidad in carrito.items():
        souvenir = get_object_or_404(Modelos_Souvenirs, id=souvenir_id)

        if souvenir.nro_stock < cantidad:
            continue

        DetalleVenta.objects.create(
            venta=venta,
            souvenir=souvenir,
            cantidad=cantidad
        )

        souvenir.nro_stock -= cantidad
        souvenir.save()

    request.session["carrito"] = {}
    request.session.modified = True

    return redirect("souvenirs_list")