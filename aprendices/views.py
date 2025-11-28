from django.shortcuts import render, get_object_or_404
from .models import Aprendiz

def home(request):
    """Vista principal / Home"""
    total_aprendices = Aprendiz.objects.count()
    
    contexto = {
        'total': total_aprendices,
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