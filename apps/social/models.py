from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.users.models import Usuario
from apps.library.models import Libro

class Resena(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='resenas')
    
    calificacion = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Estrellas de 1 a 5"
    )
    comentario = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reseña de {self.usuario} en {self.libro}"