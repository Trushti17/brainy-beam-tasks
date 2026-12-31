from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import FitnessClass
from .forms import FitnessClassForm

def class_list(request):
    return render(request, "class_schedules/list.html", {"classes": FitnessClass.objects.select_related("trainer").order_by("starts_at")})

@login_required
def class_create(request):
    form = FitnessClassForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("class_list")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Class"})
