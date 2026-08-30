import logging
from rest_framework import viewsets
from apps.users.models import User
from apps.users.serializers import UserSerializer

# This will use the 'apps' logger we configured in base.py!
logger = logging.getLogger(__name__)

class UserViewSet(viewsets.ModelViewSet):
    """
    Industry standard ModelViewSet for the User model.
    This automatically creates list, create, retrieve, update, and destroy actions.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def perform_create(self, serializer):
        # We hook into perform_create to add some logging when a user is made
        user = serializer.save()
        logger.info("New user created via API: %s", user.email)
