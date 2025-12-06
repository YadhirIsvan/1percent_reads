from rest_framework import serializers
from .models import ProgresoLectura
from apps.library.serializers import LibroSerializer

class ProgresoSerializer(serializers.ModelSerializer):
    # Incluimos los datos del libro para mostrar portada en el perfil
    libro_detalle = LibroSerializer(source='libro', read_only=True)

    class Meta:
        model = ProgresoLectura
        fields = ['id', 'usuario', 'libro', 'libro_detalle', 'estado', 'paginas_leidas', 'porcentaje_avance']
        read_only_fields = ['usuario', 'porcentaje_avance']