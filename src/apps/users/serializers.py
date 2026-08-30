from rest_framework import serializers
from apps.users.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        # Exclude passwords since we are using OAuth, but include useful fields
        fields = ['id', 'email', 'name', 'is_active', 'is_staff']
        read_only_fields = ['id', 'is_active', 'is_staff']
