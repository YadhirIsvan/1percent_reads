import os
from django.core.wsgi import get_wsgi_application

# Apuntamos a tu archivo settings.py
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

application = get_wsgi_application()