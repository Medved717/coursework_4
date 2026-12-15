from random import choice

from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy
from django.utils import timezone
from mailings.forms import MailingForm
from mailings.models import Mailing


class MailingsCreateView(CreateView):
    model = Mailing
    template_name = 'mailings/form_mailing.html'
    form_class = MailingForm
    context_object_name = 'mailing'
    success_url = reverse_lazy('mailings:list_mailings')


class MailingsListView(ListView):
    model = Mailing
    template_name = 'mailings/list_mailings.html'
    context_object_name = 'mailings'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        mailings = context['mailings']
        datetime_now = timezone.now()

        for mailing in mailings:
            new_status = Mailing.STATUS_CREATED
            if mailing.start_time < datetime_now < mailing.end_time:
                new_status = Mailing.STATUS_RUNNING
            elif mailing.end_time < datetime_now :
                new_status = Mailing.STATUS_COMPLETED

            if mailing.status != new_status:
                mailing.status = new_status
                mailing.save(update_fields=['status'])

        return context



class MailingsUpdateView(UpdateView):
    model = Mailing
    template_name = 'mailings/form_mailing.html'
    form_class = MailingForm
    context_object_name = 'mailing'

    def get_success_url(self):
        return reverse_lazy('mailings:detail_mailing', kwargs={'pk': self.object.pk})


class MailingsDetailView(DetailView):
    model = Mailing
    template_name = 'mailings/detail_mailing.html'
    context_object_name = 'mailing'


class MailingsDeleteView(DeleteView):
    model = Mailing
    template_name = 'mailings/delete_mailing.html'
    context_object_name = 'mailing'
    success_url = reverse_lazy('mailings:list_mailings')
