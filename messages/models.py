from django.db import models

class Message(models.Model):
    topic_letter = models.CharField(max_length=250, verbose_name='Тема письма', help_text='Введите тему письма')
    body_letter = models.TextField(verbose_name='Тело письма', help_text='Введите текст письма')

    def __str__(self):
        return self.topic_letter

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ('topic_letter',)


