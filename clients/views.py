from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy

from clients.forms import ClientForm
from clients.models import NewsletterRecipient


class ClientCreateView(CreateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'clients'
    success_url = reverse_lazy('clients:list_clients')


    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ClientListView(ListView):
    model = NewsletterRecipient
    template_name = 'clients/clients_list.html'
    context_object_name = 'clients'


class ClientUpdateView(UpdateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'client'

    def get_success_url(self):
        return reverse_lazy('clients:detail_client', kwargs={'pk': self.object.pk})


class ClientDetailView(DetailView):
    model = NewsletterRecipient
    template_name = 'clients/client_detail.html'
    context_object_name = 'client'


class ClientDeleteView(DeleteView):
    model = NewsletterRecipient
    template_name = 'clients/client_delete.html'
    context_object_name = 'client'
    success_url = reverse_lazy('clients:list_clients')
