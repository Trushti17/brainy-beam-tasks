from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Attendance


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["member", "date", "present", "note"]
        labels = {"member": "Member", "date": "Date", "present": "Present", "note": "Note"}
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["member"].queryset = get_user_model().objects.filter(
            is_active=True,
            is_staff=False,
            is_superuser=False,
        ).order_by("username")
        if not self.is_bound:
            self.initial.setdefault("date", timezone.localdate())
