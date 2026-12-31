from django.db import models
from trainers.models import Trainer

class FitnessClass(models.Model):
    title = models.CharField(max_length=120)
    trainer = models.ForeignKey(Trainer, on_delete=models.PROTECT, related_name="classes")
    starts_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=60)
    capacity = models.PositiveIntegerField(default=15)
    workout_details = models.TextField(blank=True)
    workout_plan = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} - {self.starts_at:%d %b %Y %H:%M}"
