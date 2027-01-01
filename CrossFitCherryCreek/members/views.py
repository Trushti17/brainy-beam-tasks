from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import MemberForm
from .models import Member
from core.decorators import staff_required

@login_required
def profile(request):
    member, _ = Member.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, "Member data saved successfully.")
            return redirect("member_profile")
        messages.error(request, "Member data could not be saved. Please correct the form errors.")
    else:
        form = MemberForm(instance=member)
    return render(request, "members/profile.html", {"form": form})

@staff_required
def member_list(request):
    return render(request, "members/list.html", {"members": Member.objects.select_related("user")})
