from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    bio = models.TextField(blank=True, verbose_name="Biografía")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    puntos_totales = models.PositiveIntegerField(default=0)
    # Rangos: Iniciado, Pensador, Hacedor, Visionario, Leyenda
    rango_actual = models.CharField(max_length=50, default="Iniciado")

    def __str__(self):
        return self.username