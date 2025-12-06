from django.db import models

# 1. EL MENTOR (Elon Musk, Ray Dalio, etc.)
class Mentor(models.Model):
    nombre = models.CharField(max_length=100)  # Ej: Elon Musk
    foto = models.ImageField(upload_to='mentores/', blank=True, null=True)
    ocupacion = models.CharField(max_length=150) # Ej: Fundador de Tesla & SpaceX
    frase_celebre = models.TextField(help_text="Frase icónica de la persona (General)") # Ej: "I think it is possible for ordinary people to choose to be extraordinary."

    def __str__(self):
        return self.nombre

# 2. EL LIBRO
class Libro(models.Model):
    # Relación con el Mentor
    mentor = models.ForeignKey(Mentor, on_delete=models.SET_NULL, null=True, related_name='libros_recomendados')
    
    # Lo que el mentor dice ESPECÍFICAMENTE de este libro
    resena_mentor = models.TextField(help_text="¿Por qué este mentor recomienda este libro?", blank=True)

    # Datos del Libro
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100) # El autor del libro (no el mentor)
    descripcion = models.TextField()
    portada = models.ImageField(upload_to='portadas/')
    
    # Archivos
    archivo_epub = models.FileField(upload_to='libros/epub/', blank=True, null=True)
    archivo_pdf = models.FileField(upload_to='libros/pdf/', blank=True, null=True)
    
    # Tracking
    total_paginas = models.PositiveIntegerField(help_text="Número total de páginas físicas")
    
    # Gestión
    fecha_lanzamiento = models.DateField(db_index=True, verbose_name="Fecha de Publicación")
    es_libro_semana = models.BooleanField(default=False, help_text="Marcar si es el libro destacado actual")

    def __str__(self):
        return self.titulo