from django import forms
from .models import Programa


class ProgramaForm(forms.ModelForm):
    class Meta:
        model = Programa
        fields = [
            'codigo', 'nombre', 'nivel_formacion', 'modalidad',
            'duracion_meses', 'duracion_horas', 'descripcion',
            'competencias', 'perfil_egreso', 'requisitos_ingreso',
            'centro_formacion', 'regional', 'estado'
        ]
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código único del programa (ej. PRG-001)'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo del programa'}),
            'nivel_formacion': forms.Select(attrs={'class': 'form-select'}),
            'modalidad': forms.Select(attrs={'class': 'form-select'}),
            'duracion_meses': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Duración en meses'}),
            'duracion_horas': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Duración en horas'}),
            'descripcion': forms.Textarea(attrs={'rows':4, 'class': 'form-control', 'placeholder': 'Descripción breve del programa'}),
            'competencias': forms.Textarea(attrs={'rows':4, 'class': 'form-control', 'placeholder': 'Competencias que el aprendiz adquirirá'}),
            'perfil_egreso': forms.Textarea(attrs={'rows':3, 'class': 'form-control', 'placeholder': 'Perfil de egreso'}),
            'requisitos_ingreso': forms.Textarea(attrs={'rows':3, 'class': 'form-control', 'placeholder': 'Requisitos para ingresar al programa'}),
            'centro_formacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Centro de formación responsable'}),
            'regional': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Regional'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }
