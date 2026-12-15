from django import forms
from django.core.exceptions import ValidationError
from mailings.models import Mailing


class MailingForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'message', 'recipients']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['start_time'].widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={
                'class': 'form-control',
                'placeholder': 'Введите дату и время начала рассылки',
                'type': 'datetime-local',
            }
        )

        self.fields['end_time'].widget = forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={
                'class': 'form-control',
                'placeholder': 'Введите дату и время начала рассылки',
                'type': 'datetime-local',
            }
        )
        self.fields['recipients'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Выберите пользователя.'
            }
        )

        self.fields['message'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Выберите сообщение.'
            }
        )

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('start_time') and cleaned_data.get('end_time'):
            start_time = cleaned_data.get('start_time')
            end_time = cleaned_data.get('end_time')
            if start_time >= end_time:
                raise ValidationError('Дата начала рассылки не может быть позже даты окончания рассылки.')
        return cleaned_data
