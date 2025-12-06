from django.urls import path
from .views import RegistrarDescargaView, ActualizarProgresoView, MisLibrosView

urlpatterns = [
    path('download/<int:book_id>/', RegistrarDescargaView.as_view(), name='registrar_descarga'),
    path('update/<int:book_id>/', ActualizarProgresoView.as_view(), name='actualizar_progreso'),
    path('my-library/', MisLibrosView.as_view(), name='mis_libros'),
]