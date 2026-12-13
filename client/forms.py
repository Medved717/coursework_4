from django import forms

from client.models import NewsletterRecipient


class ClientForm(forms.ModelForm):
    class Meta:
        model = NewsletterRecipient
        fields = ['email', 'full_name', 'description']