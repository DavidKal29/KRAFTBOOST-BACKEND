from dotenv import load_dotenv
import os
load_dotenv()

DB_HOST = os.getenv('PRODUCTION_DB_HOST')
DB_USER = os.getenv('PRODUCTION_DB_USER')
DB_PASSWORD = os.getenv('PRODUCTION_DB_PASSWORD')
DB_NAME = os.getenv('PRODUCTION_DB_NAME')

PRODUCTION_DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': DB_NAME,
        'USER': DB_USER,
        'PASSWORD': DB_PASSWORD,
        'HOST': DB_HOST,
        'PORT': '50013',
    }
}