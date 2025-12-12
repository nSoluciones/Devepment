from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    nombre_apellido = models.CharField(max_length=200)
    telefono_movil = models.CharField(max_length=20)
    direccion = models.TextField()
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre_apellido

class Unidad(models.Model):
    modelo = models.CharField(max_length=100)
    serial_no = models.CharField(max_length=100, unique=True)
    mac_address1 = models.CharField(max_length=17)
    mac_address2 = models.CharField(max_length=17, blank=True, null=True)
    cloud_key = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.modelo} ({self.serial_no})"

class RMA(models.Model):
    ESTADOS_RMA = [
        ('creado', 'Creado'),
        ('recibido', 'Recibido en nSoluciones'),
        ('en_revision', 'En Revisión Física'),
        ('pieza_enviada', 'Repuesto o Pieza Enviado'),
        ('pieza_recibida', 'Pieza Recibida'),
        ('pieza_reemplazada', 'Pieza Reemplazada'),
        ('acceso_remoto_agendado', 'Agendado para Acceso Remoto'),
        ('acceso_remoto_realizado', 'Acceso Remoto Realizado'),
        ('cerrado', 'Cerrado'),
        ('retirado', 'Retirado por Cliente'),
    ]

    numero_rma = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    unidad = models.ForeignKey(Unidad, on_delete=models.CASCADE)
    pieza_id = models.CharField(max_length=100, blank=True, null=True)
    observacion = models.TextField()
    nota = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=30, choices=ESTADOS_RMA, default='creado')

    # Fechas
    fecha_creacion_rma = models.DateTimeField(auto_now_add=True)
    fecha_recepcion_equipo = models.DateTimeField(blank=True, null=True)
    fecha_revision_fisica = models.DateTimeField(blank=True, null=True)
    fecha_envio_repuesto = models.DateTimeField(blank=True, null=True)
    fecha_recepcion_pieza = models.DateTimeField(blank=True, null=True)
    fecha_reemplazo_pieza = models.DateTimeField(blank=True, null=True)
    fecha_agendamiento_remoto = models.DateTimeField(blank=True, null=True)
    fecha_acceso_remoto = models.DateTimeField(blank=True, null=True)
    fecha_cierre_rma = models.DateTimeField(blank=True, null=True)
    fecha_retiro_equipo = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.numero_rma
