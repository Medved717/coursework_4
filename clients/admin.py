from django.contrib import admin

@admin.register
class ClientAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'description')
    search_fields = ('email',)

