from django.urls import path
from . import views
urlpatterns = [path("", views.my_reservations, name="my_reservations"), path("book/<int:class_id>/", views.reserve_class, name="reserve_class")]
