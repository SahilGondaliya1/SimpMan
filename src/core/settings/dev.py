from core.settings.base import ALLOWED_HOSTS
from .base import *

# override the base setttings for local environment
DEBUG = True

# we can allow  all the host locally
ALLOWED_HOSTS = ['localhost' , '127.0.0.1']


# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    'default': env.db('DATABASE_URL')
}