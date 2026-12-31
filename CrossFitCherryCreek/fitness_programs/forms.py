from django import forms
from .models import FitnessProgram
class FitnessProgramForm(forms.ModelForm):
    class Meta:
        model = FitnessProgram
        fields = ["name", "description", "duration_weeks", "fee", "active"]
