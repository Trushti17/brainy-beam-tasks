from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from members.models import Member
from trainers.models import Trainer
from reservations.models import Reservation

def home(request):
    return render(request, "core/home.html")

@login_required
def dashboard(request):
    context = {
        "member_count": Member.objects.count(),
        "trainer_count": Trainer.objects.count(),
        "reservation_count": Reservation.objects.count(),
    }
    return render(request, "core/dashboard.html", context)
