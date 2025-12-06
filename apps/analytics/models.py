from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Importamos modelos de otras apps
from apps.users.models import Usuario
from apps.library.models import Libro

class ProgresoLectura(models.Model):
    ESTADOS = [
        ('DESCARGADO', 'Solo Descargado'),
        ('EN_PROGRESO', 'Leyendo'),
        ('FINALIZADO', 'Terminado'),
    ]

    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='progresos')
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='lectores')
    
    estado = models.CharField(max_length=20, choices=ESTADOS, default='DESCARGADO')
    
    # Tracking
    paginas_leidas = models.PositiveIntegerField(default=0)
    porcentaje_avance = models.FloatField(default=0.0, validators=[MinValueValidator(0.0), MaxValueValidator(100.0)])
    
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    fecha_ultima_lectura = models.DateTimeField(auto_now=True)

    class Meta:
        # Evita duplicados: Un usuario solo tiene un registro por libro
        unique_together = ('usuario', 'libro')

    # MAGIA: Calcula el % automáticamente al guardar
    def save(self, *args, **kwargs):
        if self.libro.total_paginas > 0:
            # Regla de 3 simple
            calculo = (self.paginas_leidas / self.libro.total_paginas) * 100
            self.porcentaje_avance = round(calculo, 2) # Redondeamos a 2 decimales
        
        # Si llega al final, actualizamos estado
        if self.porcentaje_avance >= 100:
            self.estado = 'FINALIZADO'
            self.paginas_leidas = self.libro.total_paginas
            self.porcentaje_avance = 100.0
        elif self.paginas_leidas > 0:
            self.estado = 'EN_PROGRESO'
            
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.usuario.username} - {self.libro.titulo} ({self.porcentaje_avance}%)"