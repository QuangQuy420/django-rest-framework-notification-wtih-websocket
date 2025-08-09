from rest_framework import serializers
from ..models import Booking, Room
from .serializers import BookingRoomSerializer
from ..services import BookingService

class BookingCreateSerializer(serializers.ModelSerializer):
    # Custom field definitions.
    rooms = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        help_text="List of room IDs to book"
    )

    # Uses another serializer to represent related objects
    booking_rooms = BookingRoomSerializer(many=True, read_only=True)
    
    # Explicitly defines which fields to include
    class Meta:
        model = Booking
        fields = [
            'id', 'checkin_date', 'checkout_date', 'deposit', 
            'price', 'status', 'rooms', 'booking_rooms', 'created_at'
        ]
        read_only_fields = ['id', 'status', 'created_at']

    # Validate for rooms field
    def validate_rooms(self, value):
        if not value:
            raise serializers.ValidationError("At least one room must be selected.")
        
        # Field-Level Validation: Check if all rooms exist
        existing_rooms = Room.objects.filter(id__in=value)
        if existing_rooms.count() != len(value):
            raise serializers.ValidationError("One or more rooms do not exist.")
        
        return value

    # Object-Level Validation
    def validate(self, attrs):
        if attrs['checkin_date'] >= attrs['checkout_date']:
            raise serializers.ValidationError("Check-out date must be after check-in date.")
        return attrs

    def create(self, validated_data):
        user = self.context['request'].user
        return BookingService.create_booking(validated_data, user)
