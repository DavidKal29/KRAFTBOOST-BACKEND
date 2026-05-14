import os
from celery import Celery

# Usar configuración de django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','kraftboost.settings')

# Crear app
app = Celery('kraftboost')

# Conectar la app a la variable CELERY_.. en settings
app.config_from_object('django.conf:settings', namespace='CELERY')

# Buscar tasks
app.autodiscover_tasks()