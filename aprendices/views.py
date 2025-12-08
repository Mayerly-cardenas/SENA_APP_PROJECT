from django.shortcuts import render, get_object_or_404
from .models import Aprendiz
from cursos.models import Curso
from django.shortcuts import redirect
from .forms import AprendizForm
from django.contrib import messages


def home(request):
    """Vista principal / Home"""
    total_aprendices = Aprendiz.objects.count()
    total_cursos = Curso.objects.count()
    
    contexto = {
        'total': total_aprendices,
        'total_cursos': total_cursos,
    }
    
    return render(request, 'aprendices/home.html', contexto)

def aprendices(request):
    """Vista para mostrar la lista de todos los aprendices"""
    lista_aprendices = Aprendiz.objects.all()
    
    contexto = {
        'aprendices': lista_aprendices,
        'total': lista_aprendices.count()
    }
    
    return render(request, 'aprendices/lista_aprendices.html', contexto)

def detalle_aprendiz(request, id):
    """Vista para mostrar el detalle de un aprendiz específico"""
    aprendiz = get_object_or_404(Aprendiz, id=id)
    
    contexto = {
        'aprendiz': aprendiz
    }
    
    return render(request, 'aprendices/detalle_aprendiz.html', contexto)


def crear_aprendiz(request):
    if request.method == 'POST':
        form = AprendizForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aprendiz creado correctamente.')
            return redirect('aprendices:lista_aprendices')
    else:
        form = AprendizForm()

    return render(request, 'aprendices/form_aprendiz.html', {'form': form, 'titulo': 'Crear Aprendiz'})


def editar_aprendiz(request, id):
    aprendiz = get_object_or_404(Aprendiz, id=id)
    if request.method == 'POST':
        form = AprendizForm(request.POST, instance=aprendiz)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aprendiz actualizado correctamente.')
            return redirect('aprendices:detalle_aprendiz', id=aprendiz.id)
    else:
        form = AprendizForm(instance=aprendiz)

    return render(request, 'aprendices/form_aprendiz.html', {'form': form, 'titulo': 'Editar Aprendiz'})


def eliminar_aprendiz(request, id):
    aprendiz = get_object_or_404(Aprendiz, id=id)
    if request.method == 'POST':
        aprendiz.delete()
        messages.success(request, 'Aprendiz eliminado correctamente.')
        return redirect('aprendices:lista_aprendices')

    return render(request, 'aprendices/confirm_delete_aprendiz.html', {'aprendiz': aprendiz})