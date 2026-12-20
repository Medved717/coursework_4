from django.core.management import BaseCommand
from django.contrib.auth.models import Permission
from django.contrib.auth.models import Group


class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        group, _ = Group.objects.get_or_create(name='Менеджеры')
        view_permission_newsletterrecipient = Permission.objects.get(codename='view_newsletterrecipient')
        view_permission_mailing = Permission.objects.get(codename='view_mailing')
        block_permission_users = Permission.objects.get(codename='block_user')
        block_permission_mailing = Permission.objects.get(codename='block_mailing')
        group.permissions.add(view_permission_newsletterrecipient, view_permission_mailing, block_permission_users,
                              block_permission_mailing)
        group.save()
        self.stdout.write(self.style.SUCCESS(f'Группа: "{group.name}" успешно зарегистрирована.'))
