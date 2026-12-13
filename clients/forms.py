from django import forms

from clients.models import NewsletterRecipient


class ClientForm(forms.ModelForm):
    class Meta:
        model = NewsletterRecipient
        fields = ['email', 'full_name', 'description']