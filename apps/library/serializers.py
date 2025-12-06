from rest_framework import serializers
from .models import Libro, Mentor

# Serializador para el Mentor (Para que se vea su foto y cargo)
class MentorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mentor
        fields = ['id', 'nombre', 'foto', 'ocupacion', 'frase_celebre']

# Serializador del Libro
class LibroSerializer(serializers.ModelSerializer):
    # Aquí incrustamos al Mentor completo dentro del JSON del libro
    mentor_detalle = MentorSerializer(source='mentor', read_only=True)

    class Meta:
        model = Libro
        fields = [
            'id', 
            'titulo', 
            'autor', 
            'descripcion', 
            'portada', 
            'archivo_epub', 
            'archivo_pdf', 
            'total_paginas', 
            'mentor',           # ID del mentor (para lógica interna)
            'mentor_detalle',   # OBJETO completo (Nombre, Foto, Cargo) para el Frontend
            'resena_mentor',    # Lo que dice del libro
            'es_libro_semana'
        ]