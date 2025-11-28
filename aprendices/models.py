
from django.db import models

class Aprendiz(models.Model):
    documento_identidad = models.CharField(max_length=20, unique=True, verbose_name="Documento de Identidad")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    correo_electronico = models.EmailField(verbose_name="Correo Electrónico")  # ← CAMBIADO
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    ciudad = models.CharField(max_length=100, verbose_name="Ciudad")
    programa = models.CharField(max_length=200, verbose_name="Programa de Formación")
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.documento_identidad}"
    
    class Meta:
        verbose_name = "Aprendiz"
        verbose_name_plural = "Aprendices"
        ordering = ['apellido', 'nombre']