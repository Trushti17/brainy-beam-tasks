from django.db import models

class FitnessProgram(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    duration_weeks = models.PositiveIntegerField(default=4)
    fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
