from django.urls import path
from . import views
from .views import CustomLoginView
from django.contrib.auth.views import LoginView

app_name = 'users'

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_page, name='logout'),

]
