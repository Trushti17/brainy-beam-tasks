from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from class_schedules.models import FitnessClass
from .models import Reservation

@login_required
def reserve_class(request, class_id):
    fitness_class = get_object_or_404(FitnessClass, pk=class_id)
    if request.method == "POST":
        active_count = fitness_class.reservations.filter(status="booked").count()
        if active_count >= fitness_class.capacity:
            messages.error(request, "This class is full.")
        else:
            Reservation.objects.get_or_create(member=request.user, fitness_class=fitness_class)
            messages.success(request, "Reservation request processed.")
    return redirect("class_list")

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(member=request.user).select_related("fitness_class")
    return render(request, "reservations/list.html", {"reservations": reservations})
