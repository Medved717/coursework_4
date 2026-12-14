from django import forms

from messages_clients.models import Message


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['topic_letter', 'body_letter']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['topic_letter'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Введите тему письма'
            }
        )
        self.fields['body_letter'].widget.attrs.update(
            {'class': 'form-control',
            'placeholder': 'Введите сообщение'}
        )
