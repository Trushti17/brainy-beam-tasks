from django.db import models
from django.core.validators import MinValueValidator
from core.choices import FITNESS_CATEGORY_CHOICES
from trainers.models import Trainer

class FitnessClass(models.Model):
    title = models.CharField(max_length=120, choices=FITNESS_CATEGORY_CHOICES)
    trainer = models.ForeignKey(Trainer, on_delete=models.PROTECT, related_name="classes")
    starts_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=60, validators=[MinValueValidator(1)])
    capacity = models.PositiveIntegerField(default=15, validators=[MinValueValidator(1)])
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} - {self.starts_at:%d %b %Y %H:%M}"
