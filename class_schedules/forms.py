from django import forms
from .models import FitnessClass
class FitnessClassForm(forms.ModelForm):
    class Meta:
        model = FitnessClass
        fields = ["title", "trainer", "starts_at", "duration_minutes", "capacity", "workout_details", "workout_plan"]
        widgets = {"starts_at": forms.DateTimeInput(attrs={"type": "datetime-local"})}
