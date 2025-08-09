from django.db import transaction
from django.core.exceptions import ValidationError

from ..repositories import BookingRepository
from ..models import Booking, BookingRoom, Room

class BookingService:
    """
    Business logic layer for booking operations.
    Handles complex business rules and database transactions.
    """
    
    @staticmethod
    @transaction.atomic
    def create_booking(validated_data, user):
        rooms_data = validated_data.pop('rooms')
        
        # Business logic using repository
        # conflicting = BookingRepository.get_conflicting_bookings(
        #     rooms_data, 
        #     validated_data['checkin_date'],
        #     validated_data['checkout_date']
        # )
        
        # if conflicting.exists():
        #     raise ValidationError("Some rooms are not available")
        
        # Create via repository
        booking = BookingRepository.create_booking_with_rooms(
            validated_data, rooms_data, user
        )
        
        # Business logic
        if len(rooms_data) > 3:
            booking.price *= 0.9
            booking.save()
        
        return booking