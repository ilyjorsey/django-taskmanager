from django.urls import path
from .views import *

app_name = 'main'

urlpatterns = [
    path('', main_page, name='main_page'),
    path('create/', task_create, name='create_task'),
    path('tasks/task<int:task_id>', task_detail, name='task_detail'),
    path('tasks/task<int:task_id>/edit/', task_edit, name='task_edit'),
    path('tasks/task<int:task_id>/remove/', remove_task, name='remove_task'),
    path('teams/create/', team_create, name='team_create'),

]
