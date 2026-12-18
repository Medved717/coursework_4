from django.db import models

from users.models import User


class NewsletterRecipient(models.Model):
    email = models.EmailField()
    full_name = models.CharField(max_length=150, verbose_name='Фамилия, имя, отчество')
    description = models.TextField(verbose_name='Описание')
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='recipients', blank=True, null=True,
                              verbose_name='Создатель клиента')

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Получатель рассылки'
        verbose_name_plural = 'Получатели рассылок'
        ordering = ('email',)