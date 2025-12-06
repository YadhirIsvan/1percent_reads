from django.urls import path
from .views import ListaLibrosView, DetalleLibroView, LibroSemanaView

urlpatterns = [
    path('books/', ListaLibrosView.as_view(), name='lista_libros'),
    path('books/<int:pk>/', DetalleLibroView.as_view(), name='detalle_libro'),
    path('books/weekly/', LibroSemanaView.as_view(), name='libro_semana'),
]