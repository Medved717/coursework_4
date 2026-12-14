from django.views.generic import CreateView

from users.models import User


class RegisterView(CreateView):
    model = User
    form_class =UserRegister
    template_name = 'users/register_user.html'
    success_url = reverse_lazy('clients:client_')