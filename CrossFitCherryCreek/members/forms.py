from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Member


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ["phone", "date_of_birth", "emergency_contact"]
        widgets = {"date_of_birth": forms.DateInput(attrs={"type": "date"})}


class AddMemberForm(UserCreationForm):
    phone = forms.CharField(max_length=20, required=False)
    date_of_birth = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    emergency_contact = forms.CharField(max_length=100, required=False)

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username",)
