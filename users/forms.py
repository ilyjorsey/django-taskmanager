from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    last_name = forms.CharField(label='Фамилия', max_length=150)
    first_name = forms.CharField(label='Имя', max_length=150)
    patronymic = forms.CharField(label='Отчество', max_length=50)
    email = forms.EmailField(label='Почта')
    phone_number = forms.CharField(label='Номер телефона', max_length=11)
    is_superuser = forms.BooleanField(
        label='Статус суперпользователя',
        required=False,
        help_text='Указывает, что пользователь имеет все права без явного их назначения.'
    )

    class Meta:
        model = User
        fields = ('last_name', 'first_name', 'patronymic', 'email', 'phone_number', 'is_superuser')

    def save(self, commit=True):
        user = super().save(commit=False)
        # Генерация username из ФИО
        user.username = f"{self.cleaned_data['last_name']} {self.cleaned_data['first_name']} {self.cleaned_data['patronymic']}"
        if commit:
            user.save()
        return user