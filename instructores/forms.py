from django import forms
from .models import Instructor


class InstructorForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = [
            'documento_identidad', 'tipo_documento', 'nombre', 'apellido',
            'telefono', 'correo_electronico', 'fecha_nacimiento', 'ciudad',
            'direccion', 'nivel_educativo', 'especialidad', 'anos_experiencia',
            'activo', 'fecha_vinculacion'
        ]
        widgets = {
            'documento_identidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Número de documento (sin puntos)'}),
            'tipo_documento': forms.Select(attrs={'class': 'form-select'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombres'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono de contacto'}),
            'correo_electronico': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Selecciona fecha de nacimiento'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ciudad'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección completa'}),
            'nivel_educativo': forms.Select(attrs={'class': 'form-select'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Especialidad o área'}),
            'anos_experiencia': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Años de experiencia'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'fecha_vinculacion': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Fecha de vinculación'}),
        }
