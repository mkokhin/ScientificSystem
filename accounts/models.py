# accounts/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class CustomUser(AbstractUser):
    email = models.EmailField(_('email address'), unique=True)
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')
    laboratory = models.CharField(max_length=200, blank=True, verbose_name='Лаборатория')
    position = models.CharField(max_length=100, blank=True, verbose_name='Должность')
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    
    def __str__(self):
        return self.get_full_name()
    
    def get_full_name(self):
        return f'{self.last_name} {self.first_name}'.strip()