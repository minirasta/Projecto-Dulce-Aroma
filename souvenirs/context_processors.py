def carrito_context(request):
    carrito = request.session.get("carrito", {})
    total_items = sum(carrito.values())

    return {
        "carrito_total": total_items
    }