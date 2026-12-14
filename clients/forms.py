from django import forms

from clients.models import NewsletterRecipient


class ClientForm(forms.ModelForm):
    class Meta:
        model = NewsletterRecipient
        fields = ['email', 'full_name', 'description']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Введите адрес электронной почты'
            }
        )
        self.fields['full_name'].widget.attrs.update(
            {'class': 'form-control',
            'placeholder': 'Введите фамилию, имя и отчество'}
        )
        self.fields['description'].widget.attrs.update(
            {'class': 'form-control',
            'placeholder': 'Введите описание клиента'}
        )
