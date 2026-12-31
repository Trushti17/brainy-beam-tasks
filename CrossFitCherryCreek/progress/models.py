from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

class ProgressEntry(models.Model):
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    recorded_on = models.DateField()
    weight_kg = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
    )
    body_fat_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-recorded_on"]

    def __str__(self):
        return f"{self.member} - {self.recorded_on}"
