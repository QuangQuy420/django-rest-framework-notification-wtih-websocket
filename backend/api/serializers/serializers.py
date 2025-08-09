from rest_framework import serializers

from ..models import Notification, Room, BookingRoom


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


class BookingRoomSerializer(serializers.ModelSerializer):
    room_details = RoomSerializer(source='room', read_only=True)
    
    class Meta:
        model = BookingRoom
        fields = ['room', 'room_details']

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
