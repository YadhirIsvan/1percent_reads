from rest_framework import serializers
from .models import Resena

class ResenaSerializer(serializers.ModelSerializer):
    usuario_nombre = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = Resena
        fields = ['id', 'usuario_nombre', 'libro', 'calificacion', 'comentario', 'fecha_creacion']