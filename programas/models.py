from django.db import models

# Create your models here.
class Programa(models.Model):
    NIVEL_FORMACION_CHOICES = [
        ('AUX', 'Auxiliar'),
        ('OPE', 'Operario'),
        ('TEC', 'Técnica'),
        ('TGL', 'Tecnológo'),
        ('ESP', 'Especialización Tecnológica'),
        ('COM', 'Complementario'),
    ]
    
    MODALIDAD_CHOICES = [
        ('PRES', 'Presencial'),
        ('VIRT', 'Virtual'),
        ('MIXT', 'Mixta'),
    ]
    
    ESTADO_CHOICES = [
        ('ACT', 'Activo'),
        ('INA', 'Inactivo'),
        ('SUSP', 'Suspendido'),
        ('CANC', 'Cancelado'),
    ]
    
    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código del Programa")
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Programa")
    nivel_formacion = models.CharField(max_length=3, choices=NIVEL_FORMACION_CHOICES, verbose_name="Nivel de Formación")
    modalidad = models.CharField(max_length=4, choices=MODALIDAD_CHOICES, verbose_name="Modalidad")
    duracion_meses = models.PositiveIntegerField(verbose_name="Duración (meses)")
    duracion_horas = models.PositiveIntegerField(verbose_name="Duración (horas)")
    descripcion = models.TextField(verbose_name="Descripción del Programa")
    competencias = models.TextField(verbose_name="Competencias Adquiridas")
    perfil_egreso = models.TextField(verbose_name="Perfil de Egreso")
    requisitos_ingreso = models.TextField(verbose_name="Requisitos de Ingreso")
    centro_formacion = models.CharField(max_length=200, verbose_name="Centro de Formación")
    regional = models.CharField(max_length=200, verbose_name="Regional")
    estado = models.CharField(max_length=4, choices=ESTADO_CHOICES, default='ACT', verbose_name="Estado")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    fecha_registro = models.DateTimeField(auto_now=True, verbose_name="Fecha de Registro")
    
    
    
    
    
    
   
    