from django.contrib import admin

from mailings.models import Mailing, MailingAttempt


@admin.register(Mailing)
class MailersAdmin(admin.ModelAdmin):
    list_display = ('start_time', 'end_time', 'message',)
    list_filter = ('message', 'start_time', 'end_time')
    search_fields = ('message',)


@admin.register(MailingAttempt)
class MailingAttemptAdmin(admin.ModelAdmin):
    list_display = ('attempt_time', 'status', 'server_response', 'mailing')
    list_filter = ('attempt_time', 'status')
    search_fields = ('attempt_time', 'mailing')
