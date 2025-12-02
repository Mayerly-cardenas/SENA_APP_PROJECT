from django.shortcuts import render, get_object_or_404
from .models import Instructor

def lista_instructores(request):
    instructores = Instructor.objects.all()
    context = {
        'instructores': instructores,
        'total': instructores.count()
    }
    return render(request, 'instructores/lista_instructores.html', context)

def detalle_instructor(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    context = {
        'instructor': instructor
    }
    return render(request, 'instructores/detalle_instructor.html', context)