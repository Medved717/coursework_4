from django.views.generic import ListView, DetailView, TemplateView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy

from clients.forms import ClientForm
from clients.models import NewsletterRecipient


class ClientCreateView(CreateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'clients'
    success_url = reverse_lazy('clients:list_clients')


class ClientListView(ListView):
    model = NewsletterRecipient
    template_name = 'clients/clients_list.html'
    context_object_name = 'clients'


class ClientUpdateView(UpdateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'clients'
    success_url = reverse_lazy('clients:client_detail')


class ClientDetailView(DetailView):
    model = NewsletterRecipient
    template_name = 'clients/client_detail.html'
    context_object_name = 'clients'


class ClientDeleteView(DeleteView):
    model = NewsletterRecipient
    template_name = 'clients/client_delete.html'
    context_object_name = 'clients'
    success_url = reverse_lazy('clients:client_list')