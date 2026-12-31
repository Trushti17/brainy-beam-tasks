from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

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
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
