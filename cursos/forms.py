from django import forms
from .models import Curso


class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = [
            'codigo', 'nombre', 'programa', 'instructor_coordinador', 'instructores',
            'fecha_inicio', 'fecha_fin', 'horario', 'aula', 'cupos_maximos', 'estado', 'observaciones'
        ]
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código del curso (ej. CUR-001)'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del curso'}),
            'programa': forms.Select(attrs={'class': 'form-select'}),
            'instructor_coordinador': forms.Select(attrs={'class': 'form-select'}),
            'instructores': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Fecha de inicio'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Fecha de finalización'}),
            'horario': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Horario (ej. Lun-Vie 8:00-12:00)'}),
            'aula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Aula o ambiente'}),
            'cupos_maximos': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Número máximo de cupos'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'observaciones': forms.Textarea(attrs={'rows':3, 'class': 'form-control', 'placeholder': 'Observaciones (opcional)'}),
        }
