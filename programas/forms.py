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
            'descripcion': forms.Textarea(attrs={'rows':4}),
            'competencias': forms.Textarea(attrs={'rows':4}),
            'perfil_egreso': forms.Textarea(attrs={'rows':3}),
            'requisitos_ingreso': forms.Textarea(attrs={'rows':3}),
        }
