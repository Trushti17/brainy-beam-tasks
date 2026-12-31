from django.conf import settings
from django.db import models
from class_schedules.models import FitnessClass

class Reservation(models.Model):
    STATUS_CHOICES = [("booked", "Booked"), ("cancelled", "Cancelled")]
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE, related_name="reservations")
    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="booked")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["member", "fitness_class"], name="unique_member_class_reservation")]

    def __str__(self):
        return f"{self.member} - {self.fitness_class}"
