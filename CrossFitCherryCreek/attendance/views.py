from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Attendance

@login_required
def attendance_list(request):
    records = Attendance.objects.select_related("member").all()
    return render(request, "attendance/list.html", {"records": records})
