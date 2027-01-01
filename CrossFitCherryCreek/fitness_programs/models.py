from django.db import models
from django.core.validators import MinValueValidator
from core.choices import FITNESS_CATEGORY_CHOICES

class FitnessProgram(models.Model):
    name = models.CharField(max_length=120, choices=FITNESS_CATEGORY_CHOICES)
    description = models.TextField()
    duration_weeks = models.PositiveIntegerField(default=4, validators=[MinValueValidator(1)])
    fee = models.DecimalField(max_digits=8, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
