from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import ProgressEntry
from .forms import ProgressEntryForm

@login_required
def progress_list(request):
    entries = ProgressEntry.objects.filter(member=request.user)
    return render(request, "progress/list.html", {"entries": entries})

@login_required
def progress_add(request):
    form = ProgressEntryForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        entry = form.save(commit=False)
        entry.member = request.user
        entry.save()
        return redirect("progress_list")
    return render(request, "shared/form.html", {"form": form, "heading": "Add Progress"})
