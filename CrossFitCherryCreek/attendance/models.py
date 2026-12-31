from django.conf import settings
from django.db import models

class Attendance(models.Model):
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    present = models.BooleanField(default=True)
    note = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["-date"]
        constraints = [models.UniqueConstraint(fields=["member", "date"], name="unique_member_attendance_date")]

    def __str__(self):
        return f"{self.member} - {self.date}"
