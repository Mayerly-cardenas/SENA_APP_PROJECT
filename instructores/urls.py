from django.urls import path
from . import views

app_name = 'instructores'

urlpatterns = [
    path('lista/', views.lista_instructores, name='lista_instructores'),
    path('detalle/<int:pk>/', views.detalle_instructor, name='detalle_instructor'),
]
