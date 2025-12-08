from django.shortcuts import render, get_object_or_404, redirect
from .models import Instructor
from .forms import InstructorForm
from django.contrib import messages


def lista_instructores(request):
    """Lista de instructores con filtros por especialidad y ciudad."""
    qs = Instructor.objects.all()

    # opciones para select (valores únicos)
    especialidades = Instructor.objects.values_list('especialidad', flat=True).distinct()
    ciudades = Instructor.objects.values_list('ciudad', flat=True).distinct()

    # obtener filtros desde GET
    especialidad = request.GET.get('especialidad', '')
    ciudad = request.GET.get('ciudad', '')
    q = request.GET.get('q', '')

    if especialidad:
        qs = qs.filter(especialidad=especialidad)
    if ciudad:
        qs = qs.filter(ciudad=ciudad)
    if q:
        # búsqueda simple en campos relevantes
        qs = qs.filter(
            nombre__icontains=q
        ) | qs.filter(apellido__icontains=q) | qs.filter(correo_electronico__icontains=q) | qs.filter(documento_identidad__icontains=q)

    instructores = qs.order_by('apellido', 'nombre')

    context = {
        'instructores': instructores,
        'total': instructores.count(),
        'especialidades': [e for e in especialidades if e],
        'ciudades': [c for c in ciudades if c],
        'selected_especialidad': especialidad,
        'selected_ciudad': ciudad,
        'q': q,
    }
    return render(request, 'instructores/lista_instructores.html', context)


def detalle_instructor(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    context = {
        'instructor': instructor
    }
    return render(request, 'instructores/detalle_instructor.html', context)


def crear_instructor(request):
    if request.method == 'POST':
        form = InstructorForm(request.POST)
        if form.is_valid():
            nuevo = form.save()
            messages.success(request, 'Instructor creado correctamente.')
            return redirect('instructores:detalle_instructor', pk=nuevo.pk)
    else:
        form = InstructorForm()
    return render(request, 'instructores/form_instructor.html', {'form': form, 'accion': 'Crear Instructor'})


def editar_instructor(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    if request.method == 'POST':
        form = InstructorForm(request.POST, instance=instructor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Instructor actualizado correctamente.')
            return redirect('instructores:detalle_instructor', pk=instructor.pk)
    else:
        form = InstructorForm(instance=instructor)
    return render(request, 'instructores/form_instructor.html', {'form': form, 'accion': 'Editar Instructor'})


def eliminar_instructor(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    if request.method == 'POST':
        instructor.delete()
        messages.success(request, 'Instructor eliminado correctamente.')
        return redirect('instructores:lista_instructores')
    return render(request, 'instructores/confirm_delete_instructor.html', {'instructor': instructor})