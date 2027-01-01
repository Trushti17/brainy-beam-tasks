from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_http_methods
from .forms import AddMemberForm, MemberForm
from .models import Member
from core.decorators import staff_required


@login_required
def profile(request):
    if request.user.is_staff:
        return redirect("member_add")

    member, _ = Member.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            member = form.save()
            messages.success(
                request,
                (
                    f"Your member record was saved successfully for "
                    f"{request.user.username}. Phone: {member.phone or 'Not provided'}, "
                    f"Date of birth: {member.date_of_birth or 'Not provided'}, "
                    f"Emergency contact: {member.emergency_contact or 'Not provided'}."
                ),
            )
            return redirect("member_profile")
        messages.error(request, "Member data could not be saved. Please correct the form errors.")
    else:
        form = MemberForm(instance=member)
    return render(request, "members/profile.html", {"form": form})


@staff_required
def member_list(request):
    members = Member.objects.select_related("user").filter(
        user__is_active=True,
        user__is_staff=False,
        user__is_superuser=False,
    )
    return render(request, "members/list.html", {"members": members})


@staff_required
def member_add(request):
    form = AddMemberForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user = form.save()
            Member.objects.create(
                user=user,
                phone=form.cleaned_data["phone"],
                date_of_birth=form.cleaned_data["date_of_birth"],
                emergency_contact=form.cleaned_data["emergency_contact"],
            )
        messages.success(request, f"Member account for {user.username} was created successfully.")
        return redirect("member_list")
    if request.method == "POST":
        error_details = "; ".join(
            f"{form.fields[field].label if field in form.fields else 'Form'}: "
            f"{', '.join(str(error) for error in errors)}"
            for field, errors in form.errors.items()
        )
        messages.error(
            request,
            f"Member could not be added. {error_details}",
        )
    return render(request, "members/add.html", {"form": form})


@staff_required
@require_http_methods(["GET", "POST"])
def member_remove(request, member_id):
    member = get_object_or_404(
        Member.objects.select_related("user"),
        pk=member_id,
        user__is_active=True,
        user__is_staff=False,
        user__is_superuser=False,
    )
    if request.method == "POST":
        member.user.is_active = False
        member.user.save(update_fields=["is_active"])
        messages.success(
            request,
            f"Member {member.user.username} was removed from the active member list. Their records were preserved.",
        )
        return redirect("member_list")
    return render(request, "members/confirm_remove.html", {"member": member})
