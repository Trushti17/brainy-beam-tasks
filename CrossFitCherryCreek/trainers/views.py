from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Trainer
from .forms import TrainerForm

def trainer_list(request):
    return render(request, "trainers/list.html", {"trainers": Trainer.objects.filter(active=True)})

@login_required
def trainer_create(request):
    form = TrainerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("trainer_list")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Trainer"})
