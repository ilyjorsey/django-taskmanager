from django import forms
from django.contrib.auth import get_user_model

from .models import Tasks
from users.models import Team
from django.utils import timezone

User = get_user_model()


class TaskCreateForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'description', 'due_date', 'created_at', 'team', 'criticality']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5,
                'class': 'task-description-input',
                'placeholder': 'Введите описание задачи...'
            }),
            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'created_at': forms.DateInput(attrs={
                'type': 'date'
            }),
            'team': forms.Select(attrs={
                'class': 'team-select'
            }),
            'criticality': forms.CheckboxInput(attrs={
                'class': 'criticality-checkbox'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Установка текущей даты как значения по умолчанию для created_at
        if not self.initial.get('created_at'):
            self.initial['created_at'] = timezone.now().date()

class TaskEditForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'description', 'team', 'criticality', 'creator']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5,
                'class': 'task-description-input',
                'placeholder': 'Введите описание задачи...'
            }),
        }


class TeamCreateForm(forms.ModelForm):
    members = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Участники команды"
    )

    class Meta:
        model = Team
        fields = ['name', 'members']
        labels = {
            'name': 'Название команды'
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }
