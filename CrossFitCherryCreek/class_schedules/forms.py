from django import forms
from .models import FitnessClass
from trainers.models import Trainer


class TrainerSelect(forms.Select):
    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex, attrs)
        trainer = getattr(value, "instance", None)
        if trainer is not None:
            option["attrs"]["data-specialization"] = trainer.specialization
        return option


class FitnessClassForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        trainers = Trainer.objects.filter(active=True).order_by("name")
        if self.is_bound:
            selected_class = self.data.get(self.add_prefix("title"))
        else:
            selected_class = self.initial.get("title") or getattr(self.instance, "title", "")

        if selected_class:
            trainers = trainers.filter(specialization=selected_class)
        self.fields["trainer"].queryset = trainers

    class Meta:
        model = FitnessClass
        fields = ["title", "trainer", "starts_at", "duration_minutes", "capacity", "description"]
        labels = {"title": "Class"}
        widgets = {
            "starts_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "trainer": TrainerSelect(),
        }
