from django.urls import path
from .views import formulario, resultado, generar_pdf

urlpatterns = [
    path('', formulario, name='formulario'),
    path('resultado/<int:id>/', resultado, name='resultado'),
    path('pdf/<int:id>/', generar_pdf, name='generar_pdf'),
]