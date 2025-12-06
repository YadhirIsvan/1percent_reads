# backend/core/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rutas de la API (v1)
    path('api/users/', include('apps.users.urls')),
    path('api/library/', include('apps.library.urls')),
    path('api/analytics/', include('apps.analytics.urls')),
    path('api/social/', include('apps.social.urls')),
]

# Para servir archivos media (portadas/epubs) en modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)