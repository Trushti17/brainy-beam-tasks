from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from class_schedules.models import FitnessClass
from .models import Reservation

@login_required
def reserve_class(request, class_id):
    fitness_class = get_object_or_404(FitnessClass, pk=class_id)
    if request.method == "POST":
        with transaction.atomic():
            fitness_class = FitnessClass.objects.select_for_update().select_related("trainer").get(pk=class_id)
            existing = Reservation.objects.filter(
                member=request.user,
                fitness_class=fitness_class,
                status="booked",
            ).exists()
            if existing:
                messages.warning(request, "You already have a booking for this class.")
            else:
                active_count = fitness_class.reservations.filter(status="booked").count()
                if active_count >= fitness_class.capacity:
                    messages.error(request, "This class is full.")
                else:
                    Reservation.objects.create(member=request.user, fitness_class=fitness_class)
                    messages.success(
                        request,
                        (
                            f"Booking saved successfully for '{fitness_class.title}'. "
                            f"Trainer: {fitness_class.trainer.name}; "
                            f"Starts: {fitness_class.starts_at:%d %b %Y %H:%M}; "
                            f"Capacity: {fitness_class.capacity}; "
                            f"Duration: {fitness_class.duration_minutes} minutes."
                        ),
                    )
    return redirect("class_list")

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(member=request.user).select_related("fitness_class")
    return render(request, "reservations/list.html", {"reservations": reservations})
