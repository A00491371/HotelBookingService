from django.db import models
from django.utils.crypto import get_random_string

class Hotel(models.Model):
    name = models.CharField(max_length=200, unique=True)
    
    def __str__(self):
        return self.name

class Reservation(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="reservations")
    checkin = models.DateField()
    checkout = models.DateField()
    confirmation_number = models.CharField(max_length=15, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.confirmation_number:
            self.confirmation_number = get_random_string(length=10).upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Res {self.confirmation_number} - {self.hotel.name}"

class Guest(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name="guests_list")
    guest_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=20)

    def __str__(self):
        return self.guest_name
