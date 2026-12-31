from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from trainers.api import TrainerViewSet
from fitness_programs.api import FitnessProgramViewSet
from class_schedules.api import FitnessClassViewSet

router = DefaultRouter()
router.register("trainers", TrainerViewSet, basename="api-trainer")
router.register("programs", FitnessProgramViewSet, basename="api-program")
router.register("classes", FitnessClassViewSet, basename="api-class")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("members/", include("members.urls")),
    path("trainers/", include("trainers.urls")),
    path("programs/", include("fitness_programs.urls")),
    path("classes/", include("class_schedules.urls")),
    path("reservations/", include("reservations.urls")),
    path("attendance/", include("attendance.urls")),
    path("progress/", include("progress.urls")),
    path("api/", include(router.urls)),
    path("api-auth/", include("rest_framework.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
