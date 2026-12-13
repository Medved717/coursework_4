from django.views.generic import ListView, DetailView, TemplateView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy
from client.models import NewsletterRecipient


class ClientCreateView(CreateView):
    model = NewsletterRecipient
    success_url = reverse_lazy('client:client_list')
    form_class = ClientForm
    context_object_name = 'client'