from django.contrib import messages
from django.shortcuts import render, redirect
from .models import FitnessClass
from .forms import FitnessClassForm
from core.decorators import staff_required

def class_list(request):
    return render(request, "class_schedules/list.html", {"classes": FitnessClass.objects.select_related("trainer").order_by("starts_at")})

@staff_required
def class_create(request):
    form = FitnessClassForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            fitness_class = form.save()
            messages.success(
                request,
                (
                    f"Class '{fitness_class.title}' was saved successfully. "
                    f"Trainer: {fitness_class.trainer.name}; "
                    f"Starts: {fitness_class.starts_at:%d %b %Y %H:%M}; "
                    f"Capacity: {fitness_class.capacity}; "
                    f"Duration: {fitness_class.duration_minutes} minutes."
                ),
            )
            return redirect("class_list")
        messages.error(request, "Class could not be saved. Please correct the form errors.")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Class"})
