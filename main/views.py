import json
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from users.models import Profile
from .forms import TaskCreateForm
from .forms import TeamCreateForm
from .models import Tasks
from .models import Team


@login_required()
def main_page(request):
    Tasks.objects.filter(
        created_at__lt=timezone.now() - timedelta(days=1)
    ).update(status='in_progress')

    tasks = Tasks.objects.all()

    teams = Team.objects.all()
    profiles = Profile.objects.all()

    return render(request, 'tasks/index.html', {'tasks': tasks, 'teams': teams, 'profiles': profiles})


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskCreateForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.creator = request.user
            task.save()
            if request.headers.get('HX-Request'):
                return HttpResponse(
                    status=204,
                    headers={'HX-Refresh': 'true'}
                )
    else:
        form = TaskCreateForm()

    return render(request, 'tasks/task_create.html', {'form': form})



def get_status(tasks):
    for task in tasks:
        if timezone.now() - task.created_at > timedelta(days=0.5):
            task.status = 'in_progress'


@login_required()
def task_detail(request, task_id: int):
    task = Tasks.objects.get(id=task_id)
    return render(request, 'tasks/task_detail.html', {'task': task})


@login_required
def task_edit(request, task_id: int):
    task = get_object_or_404(Tasks, id=task_id)
    if request.method == "POST":
        form = TaskCreateForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return HttpResponse(
                status=204,
                headers={
                    'HX-Trigger': json.dumps({
                        "movieListChanged": None,
                        "showMessage": f"{task.title} updated."

                    }),
                    'HX-Redirect': reverse('main:task_detail', args=[task.id])
                }
            )
    else:
        form = TaskCreateForm(instance=task)
    return render(request, 'tasks/task_edit.html', {
        'form': form,
        'task': task
    })


@login_required
@require_POST
def remove_task(request, task_id):
    task = get_object_or_404(Tasks, pk=task_id)
    task.delete()
    return JsonResponse({}, status=200, headers={
        'HX-Redirect': reverse('main:main_page')
    })


@login_required
def team_create(request):
    if request.method == 'POST':
        form = TeamCreateForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('HX-Request'):
                return HttpResponse(
                    status=204,
                    headers={'HX-Refresh': 'true'}
                )
    else:
        form = TeamCreateForm()

    return render(request, 'tasks/team_create.html', {'form': form})
