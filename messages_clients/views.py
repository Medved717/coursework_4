from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.core.cache import cache
from messages_clients.forms import MessageForm
from messages_clients.models import Message
from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin


def message_clients_cache_key(user):
    return f'message_clients:list:{user.pk}'


class MessageCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Message
    template_name = 'messages_clients/form_message.html'
    form_class = MessageForm
    context_object_name = 'messages'
    success_url = reverse_lazy('messages_clients:list_messages')
    permission_required = 'messages_clients.add_message'


    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        cache.delete(message_clients_cache_key(self.request.user))
        return response


class MessageListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Message
    template_name = 'messages_clients/list_messages.html'
    context_object_name = 'messages'
    permission_required = 'messages_clients.view_message'

    def get_queryset(self):
        queryset = cache.get(message_clients_cache_key(self.request.user))
        if queryset is None:
            queryset = list(Message.objects.filter(owner=self.request.user))
            cache.set(message_clients_cache_key(self.request.user), queryset, 60 * 15)
        return queryset


class MessageUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Message
    template_name = 'messages_clients/form_message.html'
    form_class = MessageForm
    context_object_name = 'message'
    permission_required = 'messages_clients.change_message'

    def get_success_url(self):
        return reverse_lazy('messages_clients:detail_message', kwargs={'pk': self.object.pk})


    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)


    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete(message_clients_cache_key(self.request.user))
        return response


class MessageDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Message
    template_name = 'messages_clients/detail_message.html'
    context_object_name = 'message'
    permission_required = 'messages_clients.view_message'


    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)


class MessageDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Message
    template_name = 'messages_clients/delete_messages.html'
    context_object_name = 'message'
    success_url = reverse_lazy('messages_clients:list_messages')
    permission_required = 'messages_clients.delete_message'


    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)


    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete(message_clients_cache_key(self.request.user))
        return response
