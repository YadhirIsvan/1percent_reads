from django.urls import path
from .views import CrearResenaView, ListaResenasLibroView

urlpatterns = [
    path('create/', CrearResenaView.as_view(), name='crear_resena'),
    path('book/<int:book_id>/', ListaResenasLibroView.as_view(), name='resenas_libro'),
]