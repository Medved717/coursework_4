from django.db import models

class NewsletterRecipient(models.Model):
    Email = models.EmailField()
    Full_name = models.CharField(max_length=150, verbose_name='Фамилия, имя, отчество')
    description = models.TextField(verbose_name='Описание')