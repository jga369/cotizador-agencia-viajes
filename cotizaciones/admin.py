from django.contrib import admin
from .models import Cliente, Cotizacion

# Registrar modelos en el admin
admin.site.register(Cliente)
admin.site.register(Cotizacion)
