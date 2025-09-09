

from django.urls import path

from .views import *

app_name = 'main'

urlpatterns = [
    path('', MainPageView.as_view(), name='main_page'),
    path('create/', TaskCreateView.as_view(), name='create_task'),
    path('tasks/', TaskListView.as_view(), name='task_list'),
    path('teams/', TeamListView.as_view(), name='team_list'),
    path('tasks/task<int:task_id>', TaskDetailView.as_view(), name='task_detail'),
    path('tasks/task<int:task_id>/edit/', TaskEditView.as_view(), name='task_edit'),
    path('tasks/task<int:task_id>/remove/', TaskRemoveView.as_view(), name='remove_task'),
    path('task/<int:task_id>/comments/', GetCommentsView.as_view(), name='get_comments'),
    path('task/<int:task_id>/comments/send/', SendCommentView.as_view(), name='send_comment'),
    path('teams/create/', TeamCreateView.as_view(), name='team_create'),
    path('teams/<int:team_id>/remove/', TeamRemoveView.as_view(), name='team_remove'),
    path('teams/<int:team_id>/edit/', TeamEditView.as_view(), name='team_edit'),

]
