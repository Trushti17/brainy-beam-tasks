from django.urls import path
from . import views
urlpatterns = [path("", views.progress_list, name="progress_list"), path("add/", views.progress_add, name="progress_add")]
