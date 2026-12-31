from django.db import models

class Trainer(models.Model):
    name = models.CharField(max_length=120)
    specialization = models.CharField(max_length=120)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    bio = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
