from rest_framework import generics, permissions
from .models import Resena
from .serializers import ResenaSerializer

# Crear Reseña
class CrearResenaView(generics.CreateAPIView):
    serializer_class = ResenaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

# Listar Reseñas de un Libro específico
class ListaResenasLibroView(generics.ListAPIView):
    serializer_class = ResenaSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        book_id = self.kwargs['book_id']
        return Resena.objects.filter(libro_id=book_id).order_by('-fecha_creacion')