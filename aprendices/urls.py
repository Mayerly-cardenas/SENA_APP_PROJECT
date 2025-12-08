from django.urls import path
from . import views

app_name = 'aprendices'

urlpatterns = [
    path('', views.home, name='home'),
    path('aprendices/', views.aprendices, name='lista_aprendices'),
    path('aprendices/<int:id>/', views.detalle_aprendiz, name='detalle_aprendiz'),
    path('aprendices/crear/', views.crear_aprendiz, name='crear_aprendiz'),
    path('aprendices/editar/<int:id>/', views.editar_aprendiz, name='editar_aprendiz'),
    path('aprendices/eliminar/<int:id>/', views.eliminar_aprendiz, name='eliminar_aprendiz'),
]