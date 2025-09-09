from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

from users.models import Team
from .models import Tasks

User = get_user_model()


class TaskCreateForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'description', 'due_date', 'created_at', 'team', 'criticality']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5,
                'class': 'form-control',
                'placeholder': 'Введите описание задачи...'
            }),
            'due_date': forms.DateInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control'
                },
                format='%Y-%m-%dT%H:%M'
            ),
            'created_at': forms.DateInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control'
                },
                format='%Y-%m-%dT%H:%M'
            ),
            'team': forms.Select(attrs={
                'class': 'form-control'
            }),
            'criticality': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }

    def clean(self):
        cleaned_data = super().clean()
        created_at = cleaned_data.get('created_at')
        due_date = cleaned_data.get('due_date')

        if created_at and due_date and due_date < created_at:
            raise ValidationError("Дата окончания не может быть раньше даты начала")


class TeamCreateForm(forms.ModelForm):
    members = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        widget=forms.SelectMultiple(attrs={'class': 'form-control'}),
        label='Участники команды',
        required=False
    )

    class Meta:
        model = Team
        fields = ['name', 'members']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['members'].initial = User.objects.filter(profile__team=self.instance)
