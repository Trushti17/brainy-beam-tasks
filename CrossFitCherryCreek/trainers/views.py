from django.shortcuts import render, redirect
from .models import Trainer
from .forms import TrainerForm
from core.decorators import staff_required

def trainer_list(request):
    return render(request, "trainers/list.html", {"trainers": Trainer.objects.filter(active=True)})

@staff_required
def trainer_create(request):
    form = TrainerForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        form.save()
        return redirect("trainer_list")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Trainer"})
