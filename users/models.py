from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(max_length=254, verbose_name='Адрес электронной почты', help_text='Введите адрес электронной почты', unique=True)
    avatar = models.ImageField(upload_to='users/media/avatars/', verbose_name='Аватар', help_text='Добавьте аватар', blank=True, null=True)
    username = None
    token = models.CharField(max_length=32, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ('email',)
        permissions = [
            ('block_user', 'block user'),
        ]