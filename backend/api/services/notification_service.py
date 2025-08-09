from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from ..models import Notification


class NotificationService:
    
    @staticmethod
    def get_admin_users():
        """Get all admin users"""
        return User.objects.filter(is_staff=True, is_active=True)
    
    @staticmethod
    def send_booking_created_notification(booking):
        admin_users = NotificationService.get_admin_users()
        
        for admin in admin_users:
            notification = Notification.objects.create(
                recipient=admin,
                title=f"New Booking #{booking.get('id')}",
                message=f"New booking created successfull",
                notification_type='booking_created',
                booking_id=booking.get('id'),
            )

            # Send real-time notification
            channel_layer = get_channel_layer()
            async_to_sync(channel_layer.group_send)(
                "admins",
                {
                    "type": "send_notification",
                    "data": {
                        "title": notification.title,
                        "message": notification.message,
                        "id": notification.id
                    }
                }
            )
            print(f"Notification sent to {admin.username}: {notification.title}")

            # Send email
            NotificationService.send_email_notification(admin, notification)
    
    @staticmethod
    def send_email_notification(user, notification):
        """Send email notification"""
        try:
            subject = f"Hotel Booking System - {notification.title}"
            message = notification.message
            
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=True,
            )
            print(f"Email sent to {user.email}: {subject}")
        except Exception as e:
            print(f"Failed to send email notification: {str(e)}")