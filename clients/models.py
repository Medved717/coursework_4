from django.db import models

class NewsletterRecipient(models.Model):
    email = models.EmailField()
    full_name = models.CharField(max_length=150, verbose_name='Фамилия, имя, отчество')
    description = models.TextField(verbose_name='Описание')

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Получатель рассылки'
        verbose_name_plural = 'Получатели рассылок'
        ordering = ('email',)