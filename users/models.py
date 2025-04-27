from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    patronymic = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=11, unique=True)
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def save(self, *args, **kwargs):

        if not self.username:
            self.username = f"{self.last_name} {self.first_name} {self.patronymic}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email


class Position(models.Model):
    name = models.CharField(max_length=100, verbose_name='Наименование должности', unique=True)

    class Meta:
        verbose_name = "Должность"
        verbose_name_plural = "Должности"

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100, verbose_name='Наименование команды', unique=True)

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команды"

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Сотрудник', )
    position = models.ForeignKey(Position, on_delete=models.SET_NULL, verbose_name='Должность', null=True, blank=True)
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, verbose_name='Команды', null=True, blank=True)

    class Meta:
        verbose_name = "Состав"
        verbose_name_plural = "Состав"

    def __str__(self):
        return f"{self.user.username} - {self.position.name if self.position else 'No Position'} - {self.team.name if self.team else 'No Team'}"
