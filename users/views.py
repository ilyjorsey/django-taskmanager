from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

class CustomLoginView(LoginView):
    def get_success_url(self):
        return reverse_lazy('main:main_page')

    redirect_authenticated_user = True


def logout_page(request):
    auth_logout(request)
    return redirect('users:login')