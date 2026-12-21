from django.contrib.auth.forms import SetPasswordForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.mail import send_mail
from django.shortcuts import redirect, render, get_object_or_404
from django.views import View
from django.views.generic import CreateView, ListView
from django.contrib.auth.views import LoginView, LogoutView
import secrets
from django.contrib.auth.models import Permission, Group
from config import settings
from users.forms import FormRegister, LoginForm
from users.models import User
from django.urls import reverse_lazy


class RegisterView(CreateView):
    model = User
    form_class = FormRegister
    template_name = 'users/register_user.html'
    success_url = reverse_lazy('mailings:main_page')

    def form_valid(self, form):
        response = super().form_valid(form)
        users_group = Group.objects.get(name='Пользователи')
        self.object.groups.add(users_group)
        return response


class UserLoginView(LoginView):
    template_name = 'users/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('mailings:main_page')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('mailings:main_page')


class AmendPasswordView(View):

    def post(self, request):
        email = request.POST.get('username')
        user = User.objects.get(email=email)
        token = secrets.token_hex(16)
        user.token = token
        user.save(update_fields=['token'])
        host = request.get_host()
        url = f'http://{host}/users/email_verification/{token}/'
        send_mail(
            subject='Вы забыли свой пароль',
            message=f'Перейдите по ссылке, чтобы восстановить пароль от пользователя. {url}',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email]
        )
        return redirect('users/login')


class EmailVerificationView(View):
    def get(self, request, token):
        user = get_object_or_404(User, token=token)
        form = SetPasswordForm(user=user)
        return render(request, 'users/amend_password_result.html', {'form': form, 'token': token})

    def post(self, request, token):
        user = get_object_or_404(User, token=token)
        form = SetPasswordForm(user=user, data=request.POST)
        if form.is_valid():
            form.save()
            user.token = None
            user.save(update_fields=['token'])
            return redirect('users:login')
        return render(request, 'users/amend_password_result.html', {'form': form, 'token': token})


class UserListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = User
    template_name = 'users/list_users.html'
    context_object_name = 'users'
    permission_required = 'users.view_user'


    def get_queryset(self):
        return User.objects.filter(is_superuser=False, is_active=True)


class BlockUserView(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = 'users.block_user'

    def post(self, request, pk, *args, **kwargs):
        user = User.objects.get(pk=pk)
        user.is_active = False
        user.save()
        return redirect('users:list_users')


