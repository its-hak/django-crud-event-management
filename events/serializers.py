from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Event

User = get_user_model()

class UserNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'mobile_number', 'first_name', 'last_name')


class EventSerializer(serializers.ModelSerializer):
    owner = UserNestedSerializer(read_only=True)
    attendees = UserNestedSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = (
            'id',
            'title',
            'description',
            'date',
            'location',
            'owner',
            'attendees',
            'created_at',
            'updated_at',
        )
