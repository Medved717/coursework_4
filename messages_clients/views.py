from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy

from messages_clients.forms import MessageForm
from messages_clients.models import Message


class MessageCreateView(CreateView):
    model = Message
    template_name = 'messages_clients/form_message.html'
    form_class = MessageForm
    context_object_name = 'messages'
    success_url = reverse_lazy('messages_clients:list_messages')


class MessageListView(ListView):
    model = Message
    template_name = 'messages_clients/list_messages.html'
    context_object_name = 'messages'


class MessageUpdateView(UpdateView):
    model = Message
    template_name = 'messages_clients/form_message.html'
    form_class = MessageForm
    context_object_name = 'message'

    def get_success_url(self):
        return reverse_lazy('messages_clients:detail_message', kwargs={'pk': self.object.pk})


class MessageDetailView(DetailView):
    model = Message
    template_name = 'messages_clients/detail_message.html'
    context_object_name = 'message'


class MessageDeleteView(DeleteView):
    model = Message
    template_name = 'messages_clients/delete_messages.html'
    context_object_name = 'message'
    success_url = reverse_lazy('messages_clients:list_messages')