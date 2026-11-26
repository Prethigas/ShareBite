from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.TextChoices):
    ADMIN = "admin", "Admin"
    DONOR = "donor", "Donor"
    VOLUNTEER = "volunteer", "Volunteer"


class Status(models.TextChoices):
    AVAILABLE = "available", "Available"
    ACCEPTED = "accepted", "Accepted"
    DELIVERED = "delivered", "Delivered"


class User(AbstractUser):
    """Platform user; `role` decides what the user may do."""

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.DONOR)
    phone = models.CharField(max_length=15, blank=True)

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = Role.ADMIN
        super().save(*args, **kwargs)


class Donation(models.Model):
    """Surplus food: available -> accepted (volunteer) -> delivered (beneficiary)."""

    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="donations")
    volunteer = models.ForeignKey(
        User, null=True, blank=True, on_delete=models.SET_NULL, related_name="deliveries"
    )
    food_name = models.CharField(max_length=200)
    quantity = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    pickup_before = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.AVAILABLE)
    delivered_to = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.food_name} ({self.status})"
