from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView

from users.forms import FormRegister, LoginForm
from users.models import User
from django.urls import reverse_lazy


class RegisterView(CreateView):
    model = User
    form_class =FormRegister
    template_name = 'users/register_user.html'
    success_url = reverse_lazy('mailings:main_page')


class UserLoginView(LoginView):
    template_name = 'users/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('mailings:main_page')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('mailings:main_page')