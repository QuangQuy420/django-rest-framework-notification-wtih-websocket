from django.forms import ValidationError
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from ..serializers import BookingCreateSerializer
from ..models import Booking
from ..services import NotificationService

class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()

    def create(self, request, *args, **kwargs):
        try:
            response = super().create(request, *args, **kwargs)
            if response.status_code == status.HTTP_201_CREATED:
                booking = response.data

                # Notification
                NotificationService.send_booking_created_notification(booking)

                return Response({
                    'message': 'Booking created successfully!',
                    'booking': response.data
                }, status=status.HTTP_201_CREATED)
            return response
        except ValidationError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)