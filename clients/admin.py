from django.contrib import admin

from clients.models import NewsletterRecipient


@admin.register(NewsletterRecipient)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'description')
    search_fields = ('email',)

