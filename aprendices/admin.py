from django.contrib import admin
from .models import Aprendiz

@admin.register(Aprendiz)
class AprendizAdmin(admin.ModelAdmin):
    list_display = ('documento_identidad', 'nombre', 'apellido', 'correo_electronico', 'programa', 'ciudad')
    list_filter = ('programa', 'ciudad')
    search_fields = ('documento_identidad', 'nombre', 'apellido', 'correo_electronico')
    ordering = ('apellido', 'nombre')
    
    fieldsets = (
        ('Información Personal', {
            'fields': ('documento_identidad', 'nombre', 'apellido', 'fecha_nacimiento')
        }),
        ('Contacto', {
            'fields': ('telefono', 'correo_electronico', 'ciudad')
        }),
        ('Formación', {
            'fields': ('programa',)
        }),
    )