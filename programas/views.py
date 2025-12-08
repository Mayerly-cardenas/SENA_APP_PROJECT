from django.shortcuts import render, get_object_or_404, redirect
from .models import Programa
from .forms import ProgramaForm
from django.contrib import messages


def lista_programas(request):
    lista_programas = Programa.objects.all().order_by('nombre')
    contexto = {
        'programas': lista_programas,
        'total': lista_programas.count(),
    }
    return render(request, 'programas/lista_programas.html', contexto)


def detalle_programa(request, pk):
    programa = get_object_or_404(Programa, pk=pk)
    contexto = {
        'programa': programa,
    }
    return render(request, 'programas/detalle_programa.html', contexto)


def crear_programa(request):
    if request.method == 'POST':
        form = ProgramaForm(request.POST)
        if form.is_valid():
            nuevo = form.save()
            messages.success(request, 'Programa creado correctamente.')
            return redirect('programas:detalle_programa', pk=nuevo.pk)
    else:
        form = ProgramaForm()
    return render(request, 'programas/form_programa.html', {'form': form, 'accion': 'Crear Programa'})


def editar_programa(request, pk):
    programa = get_object_or_404(Programa, pk=pk)
    if request.method == 'POST':
        form = ProgramaForm(request.POST, instance=programa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Programa actualizado correctamente.')
            return redirect('programas:detalle_programa', pk=programa.pk)
    else:
        form = ProgramaForm(instance=programa)
    return render(request, 'programas/form_programa.html', {'form': form, 'accion': 'Editar Programa'})


def eliminar_programa(request, pk):
    programa = get_object_or_404(Programa, pk=pk)
    if request.method == 'POST':
        programa.delete()
        messages.success(request, 'Programa eliminado correctamente.')
        return redirect('programas:lista_programas')
    return render(request, 'programas/confirm_delete.html', {'programa': programa})