from django.db import models 
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True, verbose_name='Почта Пользователя')
    phone = models.CharField(max_length=20, blank=True, verbose_name="Номер телефона")
    bio = models.TextField(blank=True, verbose_name="О себе")

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return f"{self.username} ({self.email})"

    