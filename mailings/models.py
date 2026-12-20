from django.db import models

from clients.models import NewsletterRecipient
from messages_clients.models import Message
from users.models import User


class Mailing(models.Model):

    STATUS_CREATED = 'S_CREATED'
    STATUS_RUNNING = 'S_RUNNING'
    STATUS_COMPLETED = 'S_COMPLETED'

    STATUS_CHOICES = [
        (STATUS_CREATED, 'Создана'),
        (STATUS_RUNNING, 'Запущена'),
        (STATUS_COMPLETED, 'Завершена'),
    ]


    start_time = models.DateTimeField(verbose_name='Начало рассылки')
    end_time = models.DateTimeField(verbose_name='Конец рассылки')
    status = models.CharField(max_length=11, verbose_name='Статус рассылки', default=STATUS_CREATED,
                              choices=STATUS_CHOICES)
    message = models.ForeignKey(Message, on_delete=models.SET_NULL, null=True, related_name='mailings_message')
    recipients = models.ManyToManyField(NewsletterRecipient, related_name='mailings_recipients')
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='mailings', blank=True, null=True,
                              verbose_name='Создатель рассылки')


    def __str__(self):
        return (f'Рассылка со статусом - {self.status}, начало рассылки {self.start_time}, '
                f'конец рассылки {self.end_time}')

    class Meta:
        verbose_name = 'Рассылка'
        verbose_name_plural = 'Рассылки'
        ordering = ('message', 'start_time',)
        permissions = [
            ('block_mailing', 'block_mailing'),
        ]


class MailingAttempt(models.Model):

    STATUS_SUCCESS = 'success'
    STATUS_FAILED = 'failed'

    STATUS_CHOICES = [
        (STATUS_SUCCESS, 'Успешно'),
        (STATUS_FAILED, 'Не успешно')
    ]

    attempt_time = models.DateTimeField(verbose_name='Дата и время отправки', blank=True, null=True)
    status = models.CharField(max_length=7, choices=STATUS_CHOICES, verbose_name='Статус отправки')
    server_response = models.TextField(verbose_name='Ответ почтового сервера', blank=True, null=True)
    mailing = models.ForeignKey(Mailing, on_delete=models.SET_NULL, verbose_name='Объект рассылки', null=True, blank=True, related_name='mailing_attempt')


    def __str__(self):
        return f'Рассылка от {self.attempt_time} со статусом {self.status}'


    class Meta:
        verbose_name = 'Состояние рассылки'
        verbose_name_plural = 'Состояния рассылок'
        ordering = ('attempt_time',)
