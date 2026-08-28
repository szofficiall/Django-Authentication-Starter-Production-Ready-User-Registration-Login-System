from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegistrationForm
from django.contrib.auth.decorators import login_required


# First Register The User
def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(request, "User Created Successfully")

            return redirect("accounts:dashboard")

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = RegistrationForm()

    return render(request, "registration_form.html", {"form": form})


# login View
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login Successfully")
            return redirect("accounts:dashboard")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "login_page.html")


# logout views
def logout_view(request):
    logout(request)
    messages.success(request, "logout successfully")
    return redirect("accounts:login")


# dasboard views
login_required(login_url="accounts:login")


def dashboard_view(request):
    return render(request, "dashboard.html")
