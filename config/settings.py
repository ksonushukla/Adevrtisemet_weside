# # All project configuration
# import os
# from pathlib import Path
# BASE_DIR = Path(__file__).resolve().parent.parent
# SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-key-change-me-before-deploying-1234567890")
# # DEBUG = os.getenv("DEBUG", "0") == "1"  # set DEBUG=0 in production
# DEBUG = False  # local use only
# ALLOWED_HOSTS = ["localhost", "127.0.0.1","adevrtisemet-weside-2.onrender.com"]
# INSTALLED_APPS = [
#     "django.contrib.auth", "django.contrib.contenttypes",
#     "rest_framework", "rest_framework.authtoken", "corsheaders", "ads",
# ]
# MIDDLEWARE = ["corsheaders.middleware.CorsMiddleware", "django.middleware.common.CommonMiddleware"]
# ROOT_URLCONF = "config.urls"
# # MySQL by default; DB_ENGINE=sqlite is only for quick tests
# if os.getenv("DB_ENGINE") == "sqlite":
#     DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
# else:
#     DATABASES = {"default": {
#         "ENGINE": "django.db.backends.mysql",
#         "NAME": os.getenv("DB_NAME", "ads_db"),
#         "USER": os.getenv("DB_USER", "ads_user"),
#         "PASSWORD": os.getenv("DB_PASSWORD", "ads_password"),
#         "HOST": os.getenv("DB_HOST", "127.0.0.1"),
#         "PORT": os.getenv("DB_PORT", "3306"),
#         "OPTIONS": {"charset": "utf8mb4"},
#     }}
# AUTH_PASSWORD_VALIDATORS = [{"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"}]
# DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
# CORS_ALLOWED_ORIGINS = ["http://localhost:5173","http://127.0.0.1:5173","https://projectadslive.netlify.app"]  # the React dev server
# MEDIA_URL = "/media/"
# MEDIA_ROOT = BASE_DIR / "media"  # uploaded images are saved here
# USE_TZ = True
# REST_FRAMEWORK = {"DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework.authentication.TokenAuthentication"], "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"]}
# CSRF_TRUSTED_ORIGINS = [
#     "https://projectadslive.netlify.app",    
# ]


# All project configuration
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-key-change-me-before-deploying-1234567890")
# DEBUG = os.getenv("DEBUG", "0") == "1"  # set DEBUG=0 in production
DEBUG = False  # local use only
ALLOWED_HOSTS = ["localhost", "127.0.0.1", ".onrender.com"]  # changed line
INSTALLED_APPS = [
    "django.contrib.auth", "django.contrib.contenttypes",
    "rest_framework", "rest_framework.authtoken", "corsheaders", "ads",
]
MIDDLEWARE = ["corsheaders.middleware.CorsMiddleware", "django.middleware.common.CommonMiddleware"]
ROOT_URLCONF = "config.urls"
# MySQL by default; DB_ENGINE=sqlite is only for quick tests
if os.getenv("DB_ENGINE") == "sqlite":
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
else:
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": os.getenv("DB_NAME", "ads_db"),
        "USER": os.getenv("DB_USER", "ads_user"),
        "PASSWORD": os.getenv("DB_PASSWORD", "ads_password"),
        "HOST": os.getenv("DB_HOST", "127.0.0.1"),
        "PORT": os.getenv("DB_PORT", "3306"),
        "OPTIONS": {"charset": "utf8mb4"},
    }}
AUTH_PASSWORD_VALIDATORS = [{"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"}]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
CORS_ALLOWED_ORIGINS = ["http://localhost:5173","http://127.0.0.1:5173","https://projectadslive.netlify.app"]  # the React dev server
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"  # uploaded images are saved here
USE_TZ = True
REST_FRAMEWORK = {"DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework.authentication.TokenAuthentication"], "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"]}
CSRF_TRUSTED_ORIGINS = [
    "https://projectadslive.netlify.app",    
]