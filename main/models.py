from django.conf import settings
from django.db import models
from django.utils import timezone

from users.models import Team


class Tasks(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В процессе'),
        ('finalizing ', 'Завершается'),
        ('completed', 'Завершена'),
        ('cancelled', 'Отменена')
    ]
    title = models.CharField(max_length=250, verbose_name="Заголовок")
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_tasks',
                                verbose_name='Создатель задачи')
    description = models.CharField(max_length=10000, verbose_name='Описание задачи')
    due_date = models.DateField(verbose_name='Дата окончания', null=True)
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата начала", null=True)
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='team_tasks',
                             verbose_name="Выполняющая команда")
    criticality = models.BooleanField(default=False, verbose_name='Критичность')

    def __str__(self):
        return self.title


class Comments(models.Model):
    task = models.ForeignKey(Tasks, on_delete=models.CASCADE, related_name='comments', verbose_name="Задача")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    comment = models.TextField(max_length=5000, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Комментарий от {self.user} к задаче '{self.task}'"
