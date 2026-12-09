import secrets
"""
Configurações do studia.

Ideia central: o código é o mesmo em qualquer ambiente (seu computador,
servidor de produção). O que muda -- segredos, hosts permitidos, banco de
dados, modo DEBUG -- vem de VARIÁVEIS DE AMBIENTE, nunca fica escrito aqui.
Assim nenhum segredo vai para o GitHub.
"""
import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent  # src/backend
REPO_ROOT = BASE_DIR.parent.parent                 # raiz do repositório

# Em desenvolvimento, lê o arquivo .env da raiz (que NÃO é versionado).
# Em produção não existe .env: o provedor injeta as variáveis direto.
load_dotenv(REPO_ROOT / ".env")


def env_bool(name, default=False):
    """Lê uma variável de ambiente como verdadeiro/falso."""
    return os.environ.get(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


def env_list(name, default=""):
    """Lê uma lista separada por vírgulas (ex.: 'a.com,b.com')."""
    return [i.strip() for i in os.environ.get(name, default).split(",") if i.strip()]


# --- Segurança básica -------------------------------------------------------

# Seguro por padrão: se ninguém disser nada, DEBUG fica DESLIGADO.
DEBUG = env_bool("DEBUG", False)

SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = secrets.token_urlsafe(50)
    else:
        # Em produção, recusa iniciar sem chave em vez de usar uma fraca.
        raise ImproperlyConfigured("Defina a variável de ambiente SECRET_KEY.")

ALLOWED_HOSTS = env_list("ALLOWED_HOSTS", "localhost,127.0.0.1")
CSRF_TRUSTED_ORIGINS = env_list("CSRF_TRUSTED_ORIGINS")  # ex.: https://studia.exemplo.com


# --- Aplicações -------------------------------------------------------------

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework.authtoken",
    "drf_spectacular",
    "atividades",
    "contas",
    # Seus apps (ex.: "tarefas") entram aqui depois de criados com `startapp`.
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # serve CSS/JS em produção
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# --- Banco de dados ---------------------------------------------------------

# Local: SQLite (padrão). Produção: defina DATABASE_URL (ex.: PostgreSQL).
# O mesmo código funciona nos dois; só a variável muda.
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
    )
}


# --- Senhas -----------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# --- Idioma e fuso ----------------------------------------------------------

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True


# --- Arquivos estáticos (CSS, JS, imagens) ----------------------------------

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"  # destino do `collectstatic` (não versionado)
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# --- Endurecimento para produção (só vale quando DEBUG está desligado) ------

if not DEBUG:
    SECURE_SSL_REDIRECT = env_bool("SECURE_SSL_REDIRECT", True)  # http -> https
    SESSION_COOKIE_SECURE = True   # cookie de sessão só trafega por HTTPS
    CSRF_COOKIE_SECURE = True      # idem para o cookie do CSRF
    SECURE_HSTS_SECONDS = int(os.environ.get("SECURE_HSTS_SECONDS", "3600"))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    # Atrás do proxy do provedor (Render, Railway etc.), o Django só vê HTTP.
    # Esta linha o faz confiar no cabeçalho do proxy. Ative SOMENTE nesse caso.
    if env_bool("BEHIND_PROXY", False):
        SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "60/minute",
        "user": "300/minute",
    },
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Studia API",
    "DESCRIPTION": "API REST para gerenciamento de disciplinas, atividades acadêmicas e consulta de feriados nacionais (BrasilAPI).",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}
LOGIN_URL = "contas:login"
LOGIN_REDIRECT_URL = "atividades:dashboard"
LOGOUT_REDIRECT_URL = "contas:login"