from django.urls import path
from . import views

app_name = 'aprendices'

urlpatterns = [
    path('', views.home, name='home'),
    path('aprendices/', views.aprendices, name='lista_aprendices'),
    path('aprendices/<int:id>/', views.detalle_aprendiz, name='detalle_aprendiz'),
]