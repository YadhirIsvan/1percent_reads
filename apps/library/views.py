from rest_framework import generics, permissions
from .models import Libro
from .serializers import LibroSerializer

# Listar todos los libros (Público o Privado según decidas)
class ListaLibrosView(generics.ListAPIView):
    queryset = Libro.objects.all().order_by('-fecha_lanzamiento')
    serializer_class = LibroSerializer
    permission_classes = [permissions.AllowAny] # Deja que cualquiera vea el catálogo

# Ver detalle de un libro
class DetalleLibroView(generics.RetrieveAPIView):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    permission_classes = [permissions.AllowAny]

# Endpoint especial: Libro de la Semana
class LibroSemanaView(generics.RetrieveAPIView):
    serializer_class = LibroSerializer
    permission_classes = [permissions.AllowAny]

    def get_object(self):
        # Retorna el último libro marcado como "es_libro_semana"
        return Libro.objects.filter(es_libro_semana=True).last()