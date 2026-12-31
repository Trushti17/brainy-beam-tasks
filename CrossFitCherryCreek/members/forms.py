from django import forms
from .models import Member

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ["phone", "date_of_birth", "emergency_contact"]
        widgets = {"date_of_birth": forms.DateInput(attrs={"type": "date"})}
