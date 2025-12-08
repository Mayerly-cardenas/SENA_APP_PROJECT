from django.shortcuts import render, get_object_or_404, redirect
from .models import Curso
from .forms import CursoForm
from django.contrib import messages


def lista_cursos(request):
	"""Lista sencilla de cursos para la UI principal."""
	cursos = Curso.objects.all()

	contexto = {
		'cursos': cursos,
		'total_cursos': cursos.count(),
	}

	return render(request, 'cursos/lista_cursos.html', contexto)


def detalle_curso(request, pk):
	"""Mostrar detalle completo de un curso."""
	curso = get_object_or_404(Curso, pk=pk)

	instructores = curso.instructores.all()
	aprendices_count = curso.aprendices.count()

	contexto = {
		'curso': curso,
		'instructores': instructores,
		'aprendices_count': aprendices_count,
	}

	return render(request, 'cursos/detalle_curso.html', contexto)


def crear_curso(request):
	if request.method == 'POST':
		form = CursoForm(request.POST)
		if form.is_valid():
			nuevo = form.save()
			messages.success(request, 'Curso creado correctamente.')
			return redirect('cursos:detalle_curso', pk=nuevo.pk)
	else:
		form = CursoForm()
	return render(request, 'cursos/form_curso.html', {'form': form, 'accion': 'Crear Curso'})


def editar_curso(request, pk):
	curso = get_object_or_404(Curso, pk=pk)
	if request.method == 'POST':
		form = CursoForm(request.POST, instance=curso)
		if form.is_valid():
			form.save()
			messages.success(request, 'Curso actualizado correctamente.')
			return redirect('cursos:detalle_curso', pk=curso.pk)
	else:
		form = CursoForm(instance=curso)
	return render(request, 'cursos/form_curso.html', {'form': form, 'accion': 'Editar Curso'})


def eliminar_curso(request, pk):
	curso = get_object_or_404(Curso, pk=pk)
	if request.method == 'POST':
		curso.delete()
		messages.success(request, 'Curso eliminado correctamente.')
		return redirect('cursos:lista_cursos')
	return render(request, 'cursos/confirm_delete_curso.html', {'curso': curso})
