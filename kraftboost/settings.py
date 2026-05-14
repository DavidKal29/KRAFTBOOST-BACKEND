import sys
from dotenv import load_dotenv
import os
from pathlib import Path
from .local import LOCAL_DATABASES
from .production import PRODUCTION_DATABASES

load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG') == "True"


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'products',
    'accounts',
    'favorites',
    'orders',
    'admin_system'
]

AUTH_USER_MODEL = 'accounts.User'

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    #'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'kraftboost.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'kraftboost.wsgi.application'



# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

CORS_ALLOW_CREDENTIALS = True

FRONTEND_URL = os.getenv('PRODUCTION_FRONTEND_URL', '')
COOKIE_HTTPONLY = True
COOKIE_SAMESITE = 'Lax'
COOKIE_SECURE = False

# Url de redis y conexión con celery
REDIS_URL = os.getenv('REDIS_URL','redis://localhost:6379')
CELERY_BROKER_URL = REDIS_URL

TESTING = 'pytest' in sys.argv[0] or 'test' in sys.argv

CELERY_TASK_ALWAYS_EAGER = TESTING
CELERY_TASK_EAGER_PROPAGATES = TESTING
SEND_EMAILS = not TESTING


# Se usará sqlite en los tests
if TESTING:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
    }

    
elif DEBUG:
    ALLOWED_HOSTS = []
    
    FRONTEND_URL = os.getenv('LOCAL_FRONTEND_URL')

    CORS_ALLOWED_ORIGINS = [FRONTEND_URL]

    DATABASES = LOCAL_DATABASES

else:
    FRONTEND_URL = os.getenv('PRODUCTION_FRONTEND_URL')
    PRODUCTION_URL = os.getenv('PRODUCTION_URL')
    
    ALLOWED_HOSTS = [PRODUCTION_URL]
    CORS_ALLOWED_ORIGINS = [FRONTEND_URL]

    DATABASES = PRODUCTION_DATABASES

COOKIE_HTTPONLY = True
COOKIE_SAMESITE = 'Lax'
COOKIE_SECURE = not DEBUG