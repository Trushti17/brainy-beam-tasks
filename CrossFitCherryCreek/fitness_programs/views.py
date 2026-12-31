from django.shortcuts import render, redirect
from .models import FitnessProgram
from .forms import FitnessProgramForm
from core.decorators import staff_required

def program_list(request):
    return render(request, "fitness_programs/list.html", {"programs": FitnessProgram.objects.filter(active=True)})

@staff_required
def program_create(request):
    form = FitnessProgramForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        form.save()
        return redirect("program_list")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Fitness Program"})
