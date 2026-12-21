from django.db import models
from users.models import User

class Message(models.Model):
    topic_letter = models.CharField(max_length=250, verbose_name='Тема письма', help_text='Введите тему письма')
    body_letter = models.TextField(verbose_name='Тело письма', help_text='Введите текст письма')
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='messages', verbose_name='Сообщения для рассылок',
                              blank=True, null=True,)


    def __str__(self):
        return self.topic_letter


    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ('topic_letter',)


