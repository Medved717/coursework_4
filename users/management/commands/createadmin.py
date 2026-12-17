from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        User = get_user_model()
        user = User.objects.create(
            email='admin@mail.ru'
        )

        user.set_password('qwe123')
        user.is_active = True
        user.is_superuser = True
        user.is_staff = True
        user.save()
        self.stdout.write(self.style.SUCCESS(f'Суперпользователь: {user.email} успешно зарегистрирован.'))
