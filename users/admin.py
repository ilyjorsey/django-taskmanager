from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Position, Team, CustomUser, Profile
from .forms import CustomUserCreationForm


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('last_name', 'first_name', 'patronymic', 'email', 'phone_number', 'password1', 'password2', 'is_superuser'),
        }),
    )
    list_display = ('username', 'email', 'phone_number', 'is_staff')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('last_name', 'first_name', 'patronymic', 'email', 'phone_number')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Position)
admin.site.register(Team)
admin.site.register(Profile)
