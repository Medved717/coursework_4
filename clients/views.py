from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy

from clients.forms import ClientForm
from clients.models import NewsletterRecipient


class ClientCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'clients'
    permission_required = 'clients.add_newsletterrecipient'
    success_url = reverse_lazy('clients:list_clients')


    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ClientListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = NewsletterRecipient
    template_name = 'clients/clients_list.html'
    context_object_name = 'clients'
    permission_required = 'clients.view_newsletterrecipient'

    def get_queryset(self):
        return NewsletterRecipient.objects.filter(owner=self.request.user)


class ClientUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = NewsletterRecipient
    template_name = 'clients/client_form.html'
    form_class = ClientForm
    context_object_name = 'client'
    permission_required = 'clients.change_newsletterrecipient'

    def get_success_url(self):
        return reverse_lazy('clients:detail_client', kwargs={'pk': self.object.pk})


    def get_queryset(self):
        return NewsletterRecipient.objects.filter(owner=self.request.user)


class ClientDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = NewsletterRecipient
    template_name = 'clients/client_detail.html'
    context_object_name = 'client'
    permission_required = 'clients.view_newsletterrecipient'


    def get_queryset(self):
        return NewsletterRecipient.objects.filter(owner=self.request.user)


class ClientDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = NewsletterRecipient
    template_name = 'clients/client_delete.html'
    context_object_name = 'client'
    success_url = reverse_lazy('clients:list_clients')
    permission_required = 'clients.delete_newsletterrecipient'


    def get_queryset(self):
        return NewsletterRecipient.objects.filter(owner=self.request.user)
