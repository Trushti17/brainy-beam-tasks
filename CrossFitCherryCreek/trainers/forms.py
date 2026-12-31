from django import forms
from .models import Trainer
class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ["name", "specialization", "phone", "email", "bio", "active"]
