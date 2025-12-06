from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import ProgresoLectura
from apps.library.models import Libro
from .serializers import ProgresoSerializer

# Registrar Descarga (Crea el progreso inicial)
# apps/analytics/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from django.shortcuts import get_object_or_404
from .models import ProgresoLectura
from apps.library.models import Libro

class RegistrarDescargaView(APIView):
    # Solo usuarios logueados pueden descargar y guardar progreso
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, book_id):
        # 1. Buscamos que el libro exista
        libro = get_object_or_404(Libro, pk=book_id)
        
        # 2. MAGIA: "get_or_create"
        # Si ya lo tenía, no pasa nada (lo trae). Si no, lo crea desde cero.
        progreso, created = ProgresoLectura.objects.get_or_create(
            usuario=request.user,
            libro=libro,
            defaults={'estado': 'DESCARGADO'} # Estado inicial
        )
        
        # 3. Respondemos "Todo en orden, jefe"
        return Response(
            {
                'status': 'Descarga registrada', 
                'progreso_id': progreso.id,
                'nuevo_registro': created
            }, 
            status=status.HTTP_201_CREATED
        )
    

# Actualizar Páginas Leídas (Aquí ocurre la MAGIA del cálculo)
class ActualizarProgresoView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, book_id):
        paginas = request.data.get('paginas_leidas')
        
        # Validamos que nos manden el número
        if paginas is None:
            return Response({'error': 'Falta el campo paginas_leidas'}, status=400)

        # Buscamos EL registro que creamos cuando descargó
        # Si el usuario NO ha descargado el libro, esto dará error 404 (Seguridad)
        progreso = get_object_or_404(ProgresoLectura, usuario=request.user, libro_id=book_id)
        
        # Actualizamos
        progreso.paginas_leidas = int(paginas)
        progreso.save() # Aquí tu modelo calcula el % automáticamente
        
        return Response({
            'libro': progreso.libro.titulo,
            'paginas_leidas': progreso.paginas_leidas,
            'porcentaje': progreso.porcentaje_avance, # Este es el dato para tu circulito
            'estado': progreso.estado
        })

# Ver mis libros descargados/leídos (Para el Perfil)
class MisLibrosView(generics.ListAPIView):
    serializer_class = ProgresoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ProgresoLectura.objects.filter(usuario=self.request.user)