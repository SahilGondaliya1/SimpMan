from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.users.views import UserViewSet

app_name = 'users'

# DRF DefaultRouter automatically generates RESTful URLs for ViewSets
router = DefaultRouter()
router.register(r'', UserViewSet, basename='user')

urlpatterns = [
    # This automatically includes routes like GET /, POST /, GET /<id>/, etc.
    path('', include(router.urls)),
]
