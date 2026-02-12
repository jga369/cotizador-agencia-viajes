from django.db import models

# Creamos los modelos (base de datos)
class Cliente (models.Model):
    nombre = models.CharField(max_length=100)
    email= models.EmailField()
    telefono= models.CharField(max_length=20)
    fecha= models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nombre
    
class Cotizacion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    entradas = models.IntegerField( default=0)
    seguros = models.IntegerField( default=0)
    guias = models.IntegerField( default=0)
    vehiculos = models.IntegerField( default=0)
    alimentacion = models.IntegerField( default=0)
    fotografia = models.BooleanField(default=False)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    

def __str__(self):
    return f"Cotizacion #{self.id} - {self.nombre}"
