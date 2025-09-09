import json

from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.views import View

from users.models import Profile
from .forms import TaskCreateForm, TeamCreateForm
from .mixins import UserPositionRequiredMixin
from .models import Tasks, Team, Comments


class MainPageView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'index.html')


class TaskDetailView(LoginRequiredMixin, View):

    def get(self, request, task_id):
        task = get_object_or_404(Tasks, id=task_id)
        return render(request, 'tasks/task_detail.html', {'task': task})


class TaskListView(LoginRequiredMixin, View):
    def _get_status(self, task):
        now = timezone.now()
        if not task.created_at or not task.due_date:
            return

        if task.created_at > now:
            task.status = 'be_later'
        else:
            total_duration = task.due_date - task.created_at
            elapsed_duration = now - task.created_at

            if total_duration.total_seconds() <= 0:
                task.status = 'completed'
                return

            progress = elapsed_duration.total_seconds() / total_duration.total_seconds()

            if progress < 0.1:
                task.status = 'new'
            elif progress > 0.9:
                task.status = 'finalizing'
            elif now > task.due_date:
                task.status = 'completed'
            else:
                task.status = 'in_progress'

    def get(self, request):
        user = request.user
        try:
            if user.profile.position and user.profile.position.admin_access:
                tasks = Tasks.objects.all()
            else:
                tasks = Tasks.objects.filter(team__in=user.profile.team.all())
        except Tasks.DoesNotExist:
            tasks = Tasks.objects.none()

        for task in tasks:
            self._get_status(task)
            task.save(update_fields=["status"])

        return render(request, 'tasks/tasks_list.html', {'tasks': tasks})


class TeamListView(View):
    def get(self, request):
        user = request.user
        try:

            if user.profile.position and user.profile.position.admin_access:
                teams = Team.objects.all()
            else:
                teams = user.profile.team.all()
        except Profile.DoesNotExist:
            teams = Team.objects.none()

        profiles = Profile.objects.all()
        return render(request, 'teams/team_list.html', {'teams': teams, 'profiles': profiles})


class TaskCreateView(LoginRequiredMixin, UserPositionRequiredMixin, View):

    def get(self, request):
        form = TaskCreateForm()
        return render(request, 'tasks/task_create.html', {'form': form})

    def post(self, request):
        form = TaskCreateForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.creator = request.user
            task.save()
            return HttpResponse(
                status=204,
                headers={
                    'HX-Trigger': json.dumps({
                        "taskListChanged": None,
                        "showMessage": f"Задача {task.title} создана"
                    })
                })
        return render(request, 'tasks/task_create.html', {'form': form})


class TaskEditView(LoginRequiredMixin, UserPositionRequiredMixin, View):
    def get(self, request, task_id):
        task = get_object_or_404(Tasks, id=task_id)
        form = TaskCreateForm(instance=task)
        return render(request, 'tasks/task_create.html', {'form': form, 'task': task})

    def post(self, request, task_id):
        task = get_object_or_404(Tasks, id=task_id)
        form = TaskCreateForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return HttpResponse(
                status=204,
                headers={
                    'HX-Trigger': json.dumps({
                        "TaskDetailChanged": None,
                        "showMessage": f"Задача {task.title} обновлена"
                    }),
                    'HX-Refresh': 'true'
                })
        return render(request, 'tasks/task_create.html', {'form': form, 'task': task})


class TaskRemoveView(LoginRequiredMixin, UserPositionRequiredMixin, View):
    def post(self, request, task_id):
        task = get_object_or_404(Tasks, pk=task_id)
        task.delete()
        return JsonResponse({}, status=200, headers={
            'HX-Redirect': reverse('main:main_page')
        })


class TeamCreateView(LoginRequiredMixin, UserPositionRequiredMixin, View):
    def get(self, request):
        form = TeamCreateForm()
        return render(request, 'teams/team_create.html', {'form': form})

    def post(self, request):
        form = TeamCreateForm(request.POST)
        if form.is_valid():
            team = form.save()
            members = form.cleaned_data['members']
            for member in members:
                profile = member.profile
                profile.team.add(team)

            if request.headers.get('HX-Request'):
                return HttpResponse(
                    status=204,
                    headers={
                        'HX-Trigger': json.dumps({
                            "teamListChanged": None,
                            "showMessage": f"Команда {team.name} создана"
                        })
                    })
        return render(request, 'teams/team_create.html', {'form': form})


class TeamEditView(LoginRequiredMixin, UserPositionRequiredMixin, View):
    def get(self, request, team_id):
        team = get_object_or_404(Team, pk=team_id)
        form = TeamCreateForm(instance=team)
        return render(request, 'teams/team_create.html', {'form': form, 'team': team})

    def post(self, request, team_id):
        user = get_user_model()
        team = get_object_or_404(Team, pk=team_id)
        form = TeamCreateForm(request.POST, instance=team)
        if form.is_valid():
            team = form.save()

            current_members = set(user.objects.filter(profile__team=team))
            new_members = set(form.cleaned_data['members'])

            for user in current_members - new_members:
                profile = user.profile
                profile.team.remove(team)

            for user in new_members - current_members:
                profile = user.profile
                profile.team.add(team)

            return HttpResponse(
                status=204,
                headers={
                    'HX-Trigger': json.dumps({
                        "teamListChanged": None,
                        "showMessage": f"Команда {team.name} обновлена"
                    })
                })
        return render(request, 'teams/team_create.html', {'form': form, 'team': team})


class TeamRemoveView(LoginRequiredMixin, UserPositionRequiredMixin, View):
    def post(self, request, team_id):
        team = get_object_or_404(Team, pk=team_id)
        team_name = team.name
        team.delete()
        return HttpResponse(
            status=204,
            headers={
                'HX-Trigger': json.dumps({
                    "teamListChanged": None,
                    "showMessage": f"Команда '{team_name}' удалена",
                })
            })


class SendCommentView(LoginRequiredMixin, View):
    def post(self, request, task_id):
        task = get_object_or_404(Tasks, id=task_id)
        message = request.POST.get('message')

        if not message:
            return HttpResponse("Сообщение не может быть пустым", status=400)

        comment = Comments.objects.create(
            task=task,
            author=request.user,
            body=message
        )

        html = render_to_string('tasks/comments/comment_item.html', {'comment': comment})
        return HttpResponse(html)


class GetCommentsView(LoginRequiredMixin, View):
    def get(self, request, task_id):
        task = get_object_or_404(Tasks, id=task_id)
        comments = task.comments.all().order_by('-created_at')[:10]
        return render(request, 'tasks/comments/comments_list.html', {'comments': comments})
