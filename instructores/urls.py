from django.urls import path
from . import views

app_name = 'instructores'

urlpatterns = [
    path('lista/', views.lista_instructores, name='lista_instructores'),
    path('detalle/<int:pk>/', views.detalle_instructor, name='detalle_instructor'),
    path('crear/', views.crear_instructor, name='crear_instructor'),
    path('editar/<int:pk>/', views.editar_instructor, name='editar_instructor'),
    path('eliminar/<int:pk>/', views.eliminar_instructor, name='eliminar_instructor'),
]
