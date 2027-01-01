from django.contrib import messages
from django.shortcuts import render, redirect

from .models import Attendance
from .forms import AttendanceForm
from core.decorators import staff_required


@staff_required
def attendance_list(request):
    records = Attendance.objects.select_related("member").all()
    return render(request, "attendance/list.html", {"records": records})


@staff_required
def attendance_create(request):
    form = AttendanceForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            record = form.save()
            status = "Present" if record.present else "Absent"
            messages.success(
                request,
                f"Attendance saved for {record.member.username} on {record.date}: {status}.",
            )
            return redirect("attendance_list")
        messages.error(request, "Attendance could not be saved. Please correct the form errors.")
    return render(request, "attendance/form.html", {"form": form})
