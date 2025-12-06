from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegistrarUsuarioView, MiPerfilView, LogoutView # <--- Importa LogoutView
urlpatterns = [
    path('register/', RegistrarUsuarioView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'), # Te da el Token JWT
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', MiPerfilView.as_view(), name='mi_perfil'),
    path('logout/', LogoutView.as_view(), name='logout'),
]