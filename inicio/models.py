
from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre


class Vehiculo(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    año = models.IntegerField()
    placas = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.placas}"


class Servicio(models.Model):
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=200)
    fecha = models.DateField()
    costo = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.descripcion} - {self.vehiculo}"


class SolicitudCita(models.Model):
    SERVICIOS = [
        ('Mecánica general', 'Mecánica general'),
        ('Cambio de aceite', 'Cambio de aceite'),
        ('Diagnóstico', 'Diagnóstico'),
        ('Aire acondicionado', 'Aire acondicionado'),
        ('Otro', 'Otro'),
    ]
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('Confirmada', 'Confirmada'),
        ('Rechazada', 'Rechazada'),
    ]

    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    marca_vehiculo = models.CharField(max_length=60)
    modelo_vehiculo = models.CharField(max_length=60)
    placas = models.CharField(max_length=15, blank=True)
    servicio_solicitado = models.CharField(max_length=40, choices=SERVICIOS)
    fecha_preferida = models.DateField()
    hora_preferida = models.TimeField()
    comentarios = models.TextField(blank=True)
    estado = models.CharField(max_length=15, choices=ESTADOS, default='Pendiente')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_registro']

    def __str__(self):
        return f"{self.nombre} - {self.servicio_solicitado} ({self.estado})"
