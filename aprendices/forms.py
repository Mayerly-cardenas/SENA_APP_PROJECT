from django import forms
from .models import Aprendiz


class AprendizForm(forms.ModelForm):
    class Meta:
        model = Aprendiz
        fields = [
            'documento_identidad', 'nombre', 'apellido', 'telefono',
            'correo_electronico', 'fecha_nacimiento', 'ciudad', 'programa'
        ]
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Selecciona la fecha de nacimiento'}),
            'documento_identidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ingrese número de documento (sin puntos ni espacios)'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombres'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono de contacto (ej. 3001234567)'}),
            'correo_electronico': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ciudad de residencia'}),
            'programa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Programa de formación (ej. Técnico en Sistemas)'}),
        }

    def clean_documento_identidad(self):
        doc = self.cleaned_data.get('documento_identidad')
        return doc.strip()
