from django.conf import settings
from django.db import models

from users.models import Team


class Tasks(models.Model):
    STATUS_CHOICES = [
        ('be_later', 'Будет позже'),
        ('new', 'Новая'),
        ('in_progress', 'В процессе'),
        ('finalizing', 'Завершается'),
        ('completed', 'Завершена'),
        ('cancelled', 'Отменена')
    ]
    title = models.CharField(max_length=250, verbose_name="Заголовок")
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_tasks',
                                verbose_name='Создатель задачи')
    description = models.CharField(max_length=10000, verbose_name='Описание задачи')
    due_date = models.DateTimeField(verbose_name='Дата окончания', null=True)
    created_at = models.DateTimeField(verbose_name="Дата начала", null=True)
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='team_tasks',
                             verbose_name="Выполняющая команда")
    criticality = models.BooleanField(default=False, verbose_name='Критичность')

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Все задачи"

    def __str__(self):
        return self.title


class Comments(models.Model):
    task = models.ForeignKey(Tasks, on_delete=models.CASCADE, related_name='comments', verbose_name="Задача")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    body = models.TextField(max_length=5000, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Все комментарии"

    def __str__(self):
        return self.body[:60] + "..."
