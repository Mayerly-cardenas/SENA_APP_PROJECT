from django.db import models

# Create your models here.
class Instructor(models.Model):
    TIPO_DOCUMENTO_CHOICES = [
        ('CC', 'Cédula de Ciudadanía'),
        ('CE', 'Cédula de Extranjería'),
        ('TI', 'Tarjeta de Identidad'),
        ('PP', 'Pasaporte'),
    ]
    
    NIVEL_FORMACION_CHOICES = [
        ('TEC', 'Técnico'),
        ('TGL', 'Tecnológico'),
        ('PRE', 'Pregrado'),
        ('ESPE', 'Especialización'),
        ('MAE', 'Maestría'),
        ('DOC', 'Doctorado'),
    ]
    documento_identidad = models.CharField(max_length=20, unique=True)
    tipo_documento = models.CharField(max_length=3, choices=TIPO_DOCUMENTO_CHOICES, default="CC")
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15, null=True)
    correo_electronico = models.EmailField(null=True)
    fecha_nacimiento = models.DateField()
    ciudad = models.CharField(max_length=100, null=True)
    direccion = models.CharField(max_length=100, null=True)
    nivel_educativo = models.CharField(max_length=4, choices=NIVEL_FORMACION_CHOICES, default="TEC")
    especialidad = models.CharField(max_length=200)
    anos_experiencia= models.PositiveBigIntegerField()
    activo = models.BooleanField(default=True)
    fecha_vinculacion = models.DateField()
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.documento_identidad}"
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"