from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import date
    

# Create your models here.

class Area(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='areas/', null=True, blank=True)

    def __str__(self):
        return self.nombre
    

  
class Cliente(AbstractUser):
    rut = models.CharField(max_length=12, unique=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)

    @property
    def nav_admin(self):
        return self.groups.filter(name="administrador").exists()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Empleado (models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100)
    fecha_registro = models.DateField(auto_now_add=True)
    area = models.ForeignKey(Area, on_delete=models.SET_NULL, null=True, blank=True)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    foto = models.ImageField(upload_to='empleados/', null=True, blank=True)


    def __str__(self):
        return f"{self.cargo} {self.nombre} {self.apellido}"


class Examen(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    precio = models.PositiveIntegerField()

    def __str__(self):
        return self.nombre
    

class Solicitud(models.Model):
    nombre_solicitante = models.CharField(max_length=100)
    rut_solicitante = models.CharField(max_length=100)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    fecha_solicitud = models.DateField(auto_now_add=True)
    total = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Solicitud #{self.id}"
    

class DetalleSolicitud(models.Model):
    examen = models.ForeignKey(Examen, on_delete=models.PROTECT)
    solicitud = models.ForeignKey(Solicitud, on_delete=models.CASCADE)
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado'),
    ]
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')

    def __str__(self):
        return f"Detalle examen {self.examen.nombre} ID #{self.solicitud.id}"


class Resultado(models.Model):
    detalle_solicitud = models.OneToOneField(DetalleSolicitud, on_delete=models.CASCADE)
    fecha_resultado = models.DateField(default=date.today)
    descripcion = models.TextField()

    def __str__(self):
        return f"Resultado {self.detalle_solicitud.examen.nombre} ID #{self.detalle_solicitud.solicitud.id}"






    



