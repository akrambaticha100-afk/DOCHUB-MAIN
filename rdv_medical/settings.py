"""
Django settings for rdv_medical project.
"""
import os
import dj_database_url
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# ============================================================
# CORE
# ============================================================

SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-p(&suibaodc4xxfw_3ai2cf=^fa)sn)(4-xbc-@3b*n3kbg$aw'
)

DEBUG = False

ALLOWED_HOSTS = ['dochub-9ien.onrender.com', 'localhost', '127.0.0.1', '.onrender.com']


# ============================================================
# APPLICATIONS
# ============================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'gestion_rdv',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'rdv_medical.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'rdv_medical.wsgi.application'


# ============================================================
# DATABASE — Neon PostgreSQL
# ============================================================

DATABASES = {
    'default': dj_database_url.config(
        default='postgresql://neondb_owner:npg_3CEVsmwp1KvU@ep-wandering-violet-al4ner53.c-3.eu-central-1.aws.neon.tech/neondb?sslmode=require',
        conn_max_age=600,
    )
}


# ============================================================
# PASSWORD VALIDATION
# ============================================================

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ============================================================
# INTERNATIONALISATION
# ============================================================

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# ============================================================
# STATIC FILES
# ============================================================

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'


# ============================================================
# PRODUCTION SECURITY — Render reverse proxy
# ============================================================

# CORRECTIF 1 — Informe Django qu'il tourne derrière un proxy HTTPS.
# Render termine le TLS au niveau du proxy et forward les requêtes
# en HTTP interne avec l'en-tête X-Forwarded-Proto: https.
# Sans ce paramètre, request.is_secure() retourne False, ce qui
# désactive silencieusement tous les contrôles de sécurité HTTPS.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# CORRECTIF 2 — Obligatoire depuis Django 4.0 avec DEBUG=False.
# Le middleware CSRF vérifie que l'en-tête Origin de chaque POST
# correspond à un domaine de confiance. Sans ce paramètre, le
# formulaire de login est rejeté silencieusement et Django
# réaffiche l'erreur "identifiants incorrects".
CSRF_TRUSTED_ORIGINS = [
    'https://dochub-9ien.onrender.com',
    'https://*.onrender.com',
]

# CORRECTIF 3 — Les cookies ne doivent être transmis que sur HTTPS.
# Sans SECURE_PROXY_SSL_HEADER (correctif 1), ces flags étaient
# ignorés. Ils sont maintenant effectifs et sécurisent la session.
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

# Clé primaire par défaut
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
