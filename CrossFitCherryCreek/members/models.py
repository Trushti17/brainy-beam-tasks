from django.conf import settings
from django.db import models

class Member(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    joined_on = models.DateField(auto_now_add=True)
    emergency_contact = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_username()
