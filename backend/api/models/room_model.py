from django.db import models

class Room(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    price_per_day = models.IntegerField()
    location = models.CharField(max_length=100)
    max_person = models.IntegerField()
    utilities = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.title}"