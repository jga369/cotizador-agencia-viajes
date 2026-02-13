from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Cotizacion
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
import os
from django.conf import settings


def link_callback(uri, rel):
    if uri.startswith(settings.STATIC_URL):
        path = os.path.join(settings.BASE_DIR, uri.replace(settings.STATIC_URL, "static/"))
    else:
        path = os.path.join(settings.BASE_DIR, uri)

    return path
def formulario(request):
    if request.method == "POST":
        # PRECIOS UNITARIOS
        PRECIO_ENTRADA = 30000
        PRECIO_SEGURO = 8500
        PRECIO_GUIA = 200000
        PRECIO_VEHICULO = 21000
        PRECIO_ALIMENTACION = 40000
        PRECIO_FOTOGRAFIA = 100000

        # Crear cliente
        cliente = Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            email=request.POST.get('email'),
            telefono=request.POST.get('telefono'),
        )

        # Convertir cantidades a enteros
        entradas = int(request.POST.get('entradas') or 0)
        seguros = int(request.POST.get('seguros') or 0)
        guias = int(request.POST.get('guias') or 0)
        vehiculos = int(request.POST.get('vehiculos') or 0)
        alimentacion = int(request.POST.get('alimentacion') or 0)
        fotografia = 1 if request.POST.get('fotografia') else 0  # booleano

        # Calcular subtotales
        subtotal_entradas = entradas * PRECIO_ENTRADA
        subtotal_seguros = seguros * PRECIO_SEGURO
        subtotal_guias = guias * PRECIO_GUIA
        subtotal_vehiculos = vehiculos * PRECIO_VEHICULO
        subtotal_alimentacion = alimentacion * PRECIO_ALIMENTACION
        subtotal_fotografia = fotografia * PRECIO_FOTOGRAFIA

        # Calcular total general
        total = (
            subtotal_entradas +
            subtotal_seguros +
            subtotal_guias +
            subtotal_vehiculos +
            subtotal_alimentacion +
            subtotal_fotografia
        )

        # Crear cotización
        cotizacion = Cotizacion.objects.create(
            cliente=cliente,
            entradas=entradas,
            seguros=seguros,
            guias=guias,
            vehiculos=vehiculos,
            alimentacion=alimentacion,
            fotografia=fotografia,
            total=total
        )

        return redirect('resultado', cotizacion.id)

    return render(request, 'cotizaciones/formulario.html')


def resultado(request, id):
    cotizacion = get_object_or_404(Cotizacion, id=id)
    cliente = cotizacion.cliente

    # Recalcular subtotales para la plantilla
    PRECIO_ENTRADA = 30000
    PRECIO_SEGURO = 8500
    PRECIO_GUIA = 200000
    PRECIO_VEHICULO = 21000
    PRECIO_ALIMENTACION = 40000
    PRECIO_FOTOGRAFIA = 100000

    subtotal_entradas = cotizacion.entradas * PRECIO_ENTRADA
    subtotal_seguros = cotizacion.seguros * PRECIO_SEGURO
    subtotal_guias = cotizacion.guias * PRECIO_GUIA
    subtotal_vehiculos = cotizacion.vehiculos * PRECIO_VEHICULO
    subtotal_alimentacion = cotizacion.alimentacion * PRECIO_ALIMENTACION
    subtotal_fotografia = PRECIO_FOTOGRAFIA if cotizacion.fotografia else 0

    total = (
        subtotal_entradas +
        subtotal_seguros +
        subtotal_guias +
        subtotal_vehiculos +
        subtotal_alimentacion +
        subtotal_fotografia
    )

    return render(request, 'cotizaciones/resultado.html', {
        'cotizacion': cotizacion,
        'cliente': cliente,
        'precio_entrada': PRECIO_ENTRADA,
        'precio_seguro': PRECIO_SEGURO,
        'precio_guia': PRECIO_GUIA,
        'precio_vehiculo': PRECIO_VEHICULO,
        'precio_alimentacion': PRECIO_ALIMENTACION,
        'precio_fotografia': PRECIO_FOTOGRAFIA,
        'subtotal_entradas': subtotal_entradas,
        'subtotal_seguros': subtotal_seguros,
        'subtotal_guias': subtotal_guias,
        'subtotal_vehiculos': subtotal_vehiculos,
        'subtotal_alimentacion': subtotal_alimentacion,
        'subtotal_fotografia': subtotal_fotografia,
        'total': total
    })


def generar_pdf(request, id):
    cotizacion = get_object_or_404(Cotizacion, id=id)
    cliente = cotizacion.cliente

    # Precios unitarios para los subtotales en PDF
    PRECIO_ENTRADA = 30000
    PRECIO_SEGURO = 8500
    PRECIO_GUIA = 200000
    PRECIO_VEHICULO = 21000
    PRECIO_ALIMENTACION = 40000
    PRECIO_FOTOGRAFIA = 100000

    # Cantidades
    entradas = cotizacion.entradas or 0
    seguros = cotizacion.seguros or 0
    guias = cotizacion.guias or 0
    vehiculos = cotizacion.vehiculos or 0
    alimentacion = cotizacion.alimentacion or 0
    fotografia = 1 if cotizacion.fotografia else 0

    # Subtotales
    subtotal_entradas = entradas * PRECIO_ENTRADA
    subtotal_seguros = seguros * PRECIO_SEGURO
    subtotal_guias = guias * PRECIO_GUIA
    subtotal_vehiculos = vehiculos * PRECIO_VEHICULO
    subtotal_alimentacion = alimentacion * PRECIO_ALIMENTACION
    subtotal_fotografia = fotografia * PRECIO_FOTOGRAFIA

    total = (
        subtotal_entradas +
        subtotal_seguros +
        subtotal_guias +
        subtotal_vehiculos +
        subtotal_alimentacion +
        subtotal_fotografia
    )

    
    html = render_to_string('cotizaciones/pdf.html', {
        'cotizacion': cotizacion,
        'cliente': cliente,
        # Precios
        'precio_entrada': PRECIO_ENTRADA,
        'precio_seguro': PRECIO_SEGURO,
        'precio_guia': PRECIO_GUIA,
        'precio_vehiculo': PRECIO_VEHICULO,
        'precio_alimentacion': PRECIO_ALIMENTACION,
        'precio_fotografia': PRECIO_FOTOGRAFIA,
        #Subtotales
        'subtotal_entradas': subtotal_entradas,
        'subtotal_seguros': subtotal_seguros,
        'subtotal_guias': subtotal_guias,
        'subtotal_vehiculos': subtotal_vehiculos,
        'subtotal_alimentacion': subtotal_alimentacion,
        'subtotal_fotografia': subtotal_fotografia,
        'total': total
    })

    
    
    response = HttpResponse(content_type='application/pdf.html')
    response['Content-Disposition'] = 'inline; filename="cotizacion.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response, link_callback=link_callback)

    return response



