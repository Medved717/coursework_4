from django.core.management import BaseCommand
from django.contrib.auth.models import Permission
from django.contrib.auth.models import Group


class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        group, _ = Group.objects.get_or_create(name='Пользователи')
        add_permission_newsletterrecipient = Permission.objects.get(codename='add_newsletterrecipient')
        view_permission_newsletterrecipient = Permission.objects.get(codename='view_newsletterrecipient')
        change_permission_newsletterrecipient = Permission.objects.get(codename='change_newsletterrecipient')
        delete_permission_newsletterrecipient = Permission.objects.get(codename='delete_newsletterrecipient')
        add_permission_mailing = Permission.objects.get(codename='add_mailing')
        view_permission_mailing = Permission.objects.get(codename='view_mailing')
        change_permission_mailing = Permission.objects.get(codename='change_mailing')
        delete_permission_mailing = Permission.objects.get(codename='delete_mailing')
        add_permission_messages_clients = Permission.objects.get(codename='add_message')
        view_permission_messages_clients = Permission.objects.get(codename='view_message')
        change_permission_messages_clients = Permission.objects.get(codename='change_message')
        delete_permission_messages_clients = Permission.objects.get(codename='delete_message')

        group.permissions.add(view_permission_newsletterrecipient, delete_permission_newsletterrecipient,
                              add_permission_newsletterrecipient, change_permission_newsletterrecipient,
                              add_permission_mailing, view_permission_mailing,
                              change_permission_mailing, delete_permission_mailing,
                              add_permission_messages_clients, view_permission_messages_clients,
                              change_permission_messages_clients, delete_permission_messages_clients
                              )
        group.save()
        self.stdout.write(self.style.SUCCESS(f'Группа: "{group.name}" успешно зарегистрирована.'))
