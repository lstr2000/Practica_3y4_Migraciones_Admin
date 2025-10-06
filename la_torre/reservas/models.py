from django.db import models

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    estado = models.CharField(max_length=50, choices=[
        ('Disponible', 'Disponible'),
        ('Ocupada', 'Ocupada'),
        ('Mantenimiento', 'Mantenimiento'),
    ])

    def __str__(self):
        return self.nombre


class Sesion(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    hora_inicio = models.DateTimeField()
    hora_fin = models.DateTimeField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    pagado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sala.nombre} - {self.hora_inicio.strftime('%d/%m %H:%M')}"
