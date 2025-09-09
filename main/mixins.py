from users.models import Profile
from users.models import Position

from django.contrib.auth.mixins import UserPassesTestMixin
from django.core.exceptions import ImproperlyConfigured


class UserPositionRequiredMixin(UserPassesTestMixin):

    def get_allowed_positions(self):
        positions = Position.objects.filter(admin_access=True).values_list('name', flat=True)
        return list(positions)

    def test_func(self):
        user = self.request.user

        if not user.is_authenticated:
            return False

        try:
            position_name = user.profile.position.name
            return position_name in self.get_allowed_positions()
        except (AttributeError, Profile.DoesNotExist):
            return False
