from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy

from messages.forms import MessageForm
from messages.models import Message


class MessageCreateView(CreateView):
    model = Message
    template_name = 'messages/form_message.html'
    form_class = MessageForm
    context_object_name = 'messages'
    success_url = reverse_lazy('messages:list_clients')


class MessageListView(ListView):
    model = Message
    template_name = 'messages/list_messages.html'
    context_object_name = 'messages'


class MessageUpdateView(UpdateView):
    model = Message
    template_name = 'messages/form_messages.html'
    form_class = MessageForm
    context_object_name = 'message'

    def get_success_url(self):
        return reverse_lazy('messages:messages_detail', kwargs={'pk': self.object.pk})


class MessageDetailView(DetailView):
    model = Message
    template_name = 'messages/detail_messages.html'
    context_object_name = 'messages'


class MessageDeleteView(DeleteView):
    model = Message
    template_name = 'messages/delete_messages.html'
    context_object_name = 'message'
    success_url = reverse_lazy('messages:messages_list')