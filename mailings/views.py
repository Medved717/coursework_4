from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.utils import timezone
from django.views import View

from clients.models import NewsletterRecipient
from .services import ServiceMailing
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from mailings.forms import MailingForm
from mailings.models import Mailing, MailingAttempt
from django import views
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect

class MailingsCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Mailing
    template_name = 'mailings/form_mailing.html'
    form_class = MailingForm
    context_object_name = 'mailing'
    permission_required = 'mailings.add_mailing'
    success_url = reverse_lazy('mailings:main_page')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MailingsListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Mailing
    template_name = 'mailings/list_mailings.html'
    permission_required = 'mailings.view_mailing'
    context_object_name = 'mailings'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        mailings = context['mailings']

        for mailing in mailings:
            ServiceMailing.update_status(mailing=mailing)
        return context

    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)



class MailingsUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Mailing
    template_name = 'mailings/form_mailing.html'
    form_class = MailingForm
    permission_required = 'mailings.change_mailing'
    context_object_name = 'mailing'

    def get_success_url(self):
        return reverse_lazy('mailings:detail_mailing', kwargs={'pk': self.object.pk})


    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)


class MailingsDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Mailing
    template_name = 'mailings/detail_mailing.html'
    permission_required = 'mailings.view_mailing'
    context_object_name = 'mailing'


    def get_object(self, queryset=None):
        mailing_obj = super().get_object(queryset)
        mailing_obj = ServiceMailing.update_status(mailing=mailing_obj)
        return mailing_obj

    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)


class MailingsDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Mailing
    template_name = 'mailings/delete_mailing.html'
    context_object_name = 'mailing'
    permission_required = 'mailings.delete_mailing'
    success_url = reverse_lazy('mailings:list_mailings')


    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)


class SendMailingsView(LoginRequiredMixin, PermissionRequiredMixin, views.View):
    permission_required = 'mailings.change_mailing'

    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk, owner=self.request.user)

        success, error, message = ServiceMailing.send_mailing(mailing)

        for err in error:
            messages.error(request, err)

        if success:
            messages.success(request, message)
        else:
            messages.error(request, message)
        return redirect('mailings:detail_mailing', pk=mailing.pk)


class MainTemplateView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    template_name = 'mailings/main_page.html'
    permission_required = 'mailings.view_mailing'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        datetime_now = timezone.now()
        context['recipients_count'] = NewsletterRecipient.objects.count()
        context['mailings_count'] = Mailing.objects.count()
        user = self.request.user
        context['mailings'] = Mailing.objects.filter(start_time__lt=datetime_now, end_time__gt=datetime_now, owner=user)
        mailings_user = Mailing.objects.filter(owner=user)
        context['mailings_user'] = mailings_user
        message_success = MailingAttempt.objects.filter(mailing__owner=user, status=MailingAttempt.STATUS_SUCCESS)
        context['message_success'] = message_success.count()
        message_failed = MailingAttempt.objects.filter(mailing__owner=user, status=MailingAttempt.STATUS_FAILED)
        context['message_failed'] = message_failed.count()
        return context


class BlockMailingView(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = 'mailings.block_mailing'

    def post(self, request, *args, **kwargs):
        mailing = Mailing.objects.get(pk=request.POST.get('pk'))
        ServiceMailing.off_mailing(mailing)
        mailing.save()
        return redirect('mailings:list_mailings')