from django.contrib.auth.models import AbstractBaseUser
from django.db import models

from apps.accounts.managers import CustomUserManager


class User(AbstractBaseUser):
    objects = CustomUserManager()

    email = models.EmailField(
        verbose_name='E-Mail',
        unique=True
    )
    username = models.CharField(
        verbose_name='Username',
        max_length=40,
        unique=True
    )
    avatar = models.ImageField(
        verbose_name='Avatar',
        upload_to='avatars/',
        blank=True,
        null=True
    )
    about = models.TextField(
        verbose_name='About',
        blank=True
    )
    birth_date = models.DateField(
        verbose_name='Birth date',
        blank=True,
        null=True
    )

    is_staff = models.BooleanField(
        verbose_name='Is staff?',
        default=False
    )
    is_active = models.BooleanField(
        verbose_name='Is active?',
        default=True
    )
    data_joined = models.DateTimeField(
        verbose_name='Joined data',
        auto_now_add=True
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.username