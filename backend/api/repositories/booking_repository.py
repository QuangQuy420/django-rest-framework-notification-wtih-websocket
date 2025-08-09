from ..models import Booking, BookingRoom


class BookingRepository:
    """
    Data access layer - handles pure database operations.
    """
    
    @staticmethod
    def create_booking_with_rooms(booking_data, room_ids, user):
        """Pure database operations without business logic."""
        booking = Booking.objects.create(user=user, **booking_data)
        
        booking_rooms = [
            BookingRoom(booking=booking, room_id=room_id) 
            for room_id in room_ids
        ]
        BookingRoom.objects.bulk_create(booking_rooms)
        
        return booking
    
    @staticmethod
    def get_conflicting_bookings(room_ids, checkin_date, checkout_date):
        """Get bookings that conflict with given dates and rooms."""
        return BookingRoom.objects.filter(
            room_id__in=room_ids,
            booking__checkin_date__lt=checkout_date,
            booking__checkout_date__gt=checkin_date,
            booking__status__in=['confirmed', 'pending']
        ).select_related('booking')