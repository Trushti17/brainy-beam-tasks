from django import forms
from .models import ProgressEntry
class ProgressEntryForm(forms.ModelForm):
    class Meta:
        model = ProgressEntry
        fields = ["recorded_on", "weight_kg", "body_fat_percent", "notes"]
        widgets = {"recorded_on": forms.DateInput(attrs={"type": "date"})}
