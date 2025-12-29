from django.db import models


class Modelos_Souvenirs(models.Model):
    nombre = models.CharField(max_length=50)
    nro_id = models.IntegerField(unique=True)
    email = models.EmailField()
    nro_stock = models.IntegerField(default=0)
    imagen = models.ImageField(upload_to="souvenirs/", null=True, blank=True)
    fecha_de_creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=50)
    email = models.EmailField()
    telefono = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.nombre
    
class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Venta #{self.id} - {self.cliente}"
    
class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, related_name="detalles", on_delete=models.CASCADE)
    souvenir = models.ForeignKey(Modelos_Souvenirs, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.souvenir.nombre} x {self.cantidad}"
