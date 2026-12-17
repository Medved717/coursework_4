from users.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class FormRegister(UserCreationForm):
    class Meta:
        model = User
        fields = ['email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Введите логин'
            }
        )

        self.fields['password'].widget.attrs.update(
            {
                'class': 'form-control',
                'placeholder': 'Введите пароль'
            }
        )