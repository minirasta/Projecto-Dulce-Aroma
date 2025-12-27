from django.db import models

class Modelos_Souvenirs(models.Model):
    nombre = models.CharField(max_length=50)
    nro_id = models.IntegerField(unique=True)
    nro_stock = models.IntegerField(null=True)
    fecha_de_creacion = models.DateField(auto_now_add=True)
    email = models.EmailField()


    def __str__(self):
        return f"Nombre: {self.nombre} / Nro_id: {self.nro_id}"