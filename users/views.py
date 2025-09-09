from django.contrib.auth import logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy


class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = AuthenticationForm

    def get_success_url(self):
        return reverse_lazy('main:main_page')

    redirect_authenticated_user = True


def logout_page(request):
    auth_logout(request)
    return redirect('users:login')
