from django.utils import timezone

from clients.models import NewsletterRecipient
from .services import ServiceMailing
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from mailings.forms import MailingForm
from mailings.models import Mailing, MailingAttempt
from django import views
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect

class MailingsCreateView(CreateView):
    model = Mailing
    template_name = 'mailings/form_mailing.html'
    form_class = MailingForm
    context_object_name = 'mailing'
    success_url = reverse_lazy('mailings:main_page')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MailingsListView(ListView):
    model = Mailing
    template_name = 'mailings/list_mailings.html'
    context_object_name = 'mailings'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        mailings = context['mailings']

        for mailing in mailings:
            ServiceMailing.update_status(mailing=mailing)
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

    def get_object(self, queryset=None):
        mailing_obj = super().get_object(queryset)
        mailing_obj = ServiceMailing.update_status(mailing=mailing_obj)
        return mailing_obj


class MailingsDeleteView(DeleteView):
    model = Mailing
    template_name = 'mailings/delete_mailing.html'
    context_object_name = 'mailing'
    success_url = reverse_lazy('mailings:list_mailings')


class SendMailingsView(views.View):
    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)

        success, error, message = ServiceMailing.send_mailing(mailing)

        for err in error:
            messages.error(request, err)

        if success:
            messages.success(request, message)
        else:
            messages.error(request, message)
        return redirect('mailings:detail_mailing', pk=mailing.pk)


class MainTemplateView(TemplateView):
    template_name = 'mailings/main_page.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        datetime_now = timezone.now()
        context['recipients_count'] = NewsletterRecipient.objects.count()
        context['mailings_count'] = Mailing.objects.count()
        context['mailings'] = Mailing.objects.filter(start_time__lt=datetime_now, end_time__gt=datetime_now)
        user = self.request.user
        mailings_user = Mailing.objects.filter(owner=user)
        context['mailings_user'] = mailings_user
        message_success = MailingAttempt.objects.filter(mailing__owner=user, status='success')
        context['message_success'] = message_success.count()
        message_failed = MailingAttempt.objects.filter(mailing__owner=user, status='failed')
        context['message_failed'] = message_failed.count()
        return context