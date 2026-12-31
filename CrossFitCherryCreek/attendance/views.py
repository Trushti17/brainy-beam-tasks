from django.shortcuts import render
from .models import Attendance
from core.decorators import staff_required

@staff_required
def attendance_list(request):
    records = Attendance.objects.select_related("member").all()
    return render(request, "attendance/list.html", {"records": records})
