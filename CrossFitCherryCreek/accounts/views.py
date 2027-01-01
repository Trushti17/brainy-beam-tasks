from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView as DjangoLoginView
from django.shortcuts import render, redirect


class LoginView(DjangoLoginView):
    template_name = "accounts/login.html"

    def form_valid(self, form):
        messages.success(self.request, "Login successful.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Login failed. Check your username and password.")
        return super().form_invalid(form)

    def get_success_url(self):
        if self.request.user.is_staff:
            return super().get_success_url()
        return "/members/profile/"


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("member_profile")
        messages.error(request, "Registration failed. Please correct the highlighted form errors.")
    else:
        form = UserCreationForm()
    return render(request, "accounts/register.html", {"form": form})
