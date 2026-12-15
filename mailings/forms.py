from django import forms

from mailings.models import Mailing


class MessageForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'message', 'recipients']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['start_time'].widget = forms.DateTimeInput(format='%Y-%m-%dT%H:%M')
        self.fields['end_time'].widget = forms.DateTimeInput(format='%Y-%m-%dT%H:%M')


        self.fields['start_time'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Введите дату и время начала рассылки',
                'type': 'datetime-local'}
        )
        self.fields['end_time'].widget.attrs.update(
            {'class': 'form-control',
            'placeholder': 'Введите конечные дату и время рассылки',
             'type': 'datetime-local'}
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