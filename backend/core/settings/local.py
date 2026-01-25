from .base import *

DEBUG = True

ALLOWED_HOSTS = ["*",]

INSTALLED_APPS += [
    "django.contrib.sites",
]

# Local database (we’ll Dockerize later)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB"),
        "USER": os.getenv("POSTGRES_USER"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD"),
        "HOST": os.getenv("POSTGRES_HOST"),
        "PORT": os.getenv("POSTGRES_PORT"),
    }
}

