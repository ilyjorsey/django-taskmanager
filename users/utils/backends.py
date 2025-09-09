from django.contrib.auth.backends import ModelBackend
from django.core.exceptions import MultipleObjectsReturned
from ..models import CustomUser


class EmailAuthBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Пробуем найти по email
            user = CustomUser.objects.get(email=username)
        except CustomUser.DoesNotExist:
            try:
                # Если по email не нашли, пробуем по username
                user = CustomUser.objects.get(username=username)
            except CustomUser.DoesNotExist:
                return None
        except MultipleObjectsReturned:
            return None

        if user.check_password(password):
            return user
        return None

    def get_user(self, user_id):
        try:
            return CustomUser.objects.get(pk=user_id)
        except CustomUser.DoesNotExist:
            return None