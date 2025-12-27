from django.contrib import admin
from souvenirs.models import *


# admin.site.register(Modelos_Souvenirs)


@admin.register(Modelos_Souvenirs)
class ModelosSouvenirsAdmin(admin.ModelAdmin):

    #columnas visibles en la lista del modelo
    list_display = ("nombre", "nro_id", "nro_stock", "email", "fecha_de_creacion")

    #Columnas con enlaces clickeables para entrar en el detalle
    list_display_links = ("nombre",)

    # Campos por los que se puede buscar
    search_fields = ("nro_id",)

    # Filtros
    list_filter = ("fecha_de_creacion",)

    # Orden por defecto
    ordering = ("nro_id", "nombre",)

    # Campos de solo lectura
    readonly_fields = ("fecha_de_creacion",)